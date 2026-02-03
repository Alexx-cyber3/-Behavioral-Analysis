from flask import Flask, render_template, request, send_file, redirect, url_for
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import json
import os
import plotly.utils

# Import Modules
from src.modules.collection import collect_usage_stats, collect_call_logs
from src.modules.preprocessing import clean_usage_data, clean_call_logs
from src.modules.behavior import analyze_screen_time, analyze_sleep_disruption, analyze_social_isolation
from src.modules.emotion import profile_user
from src.modules.reporting import generate_pdf_report

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'data/uploads'
app.config['REPORT_FOLDER'] = 'data'

# Ensure directories exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Global variable to store current report path for download (in a real app, use sessions or a database)
current_report_path = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    global current_report_path
    data_source = request.form.get('data_source')
    days_to_analyze = int(request.form.get('days', 7))

    if data_source == "Simulated Data":
        raw_usage = collect_usage_stats(days=days_to_analyze)
        raw_calls = collect_call_logs(days=days_to_analyze)
    else:
        usage_file = request.files.get('usage_file')
        calls_file = request.files.get('calls_file')
        
        if usage_file and calls_file:
            usage_path = os.path.join(app.config['UPLOAD_FOLDER'], usage_file.filename)
            calls_path = os.path.join(app.config['UPLOAD_FOLDER'], calls_file.filename)
            usage_file.save(usage_path)
            calls_file.save(calls_path)
            
            raw_usage = pd.read_csv(usage_path)
            raw_calls = pd.read_csv(calls_path)
        else:
            return "Please upload both Usage and Call Log files.", 400

    # 2. Preprocessing
    usage_df = clean_usage_data(raw_usage)
    calls_df = clean_call_logs(raw_calls)

    # 3. Calculations
    screen_stats = analyze_screen_time(usage_df)
    sleep_events = analyze_sleep_disruption(usage_df)
    social_stats = analyze_social_isolation(calls_df, usage_df)

    # Merge for profiling
    full_metrics = {**screen_stats, **social_stats, 'sleep_disruption_events': sleep_events}
    profile = profile_user(full_metrics)

    # 4. Generate Charts
    # Hourly Usage Pattern
    hourly_counts = usage_df.groupby('hour')['duration_seconds'].sum().reset_index()
    hourly_counts['hours'] = hourly_counts['duration_seconds'] / 3600
    fig_hourly = px.bar(hourly_counts, x='hour', y='hours', title="Usage Intensity by Hour of Day")
    fig_hourly_json = json.dumps(fig_hourly, cls=plotly.utils.PlotlyJSONEncoder)

    # App Category Distribution
    cat_counts = usage_df['category'].value_counts()
    fig_pie = px.pie(values=cat_counts.values, names=cat_counts.index, title="App Categories")
    fig_pie_json = json.dumps(fig_pie, cls=plotly.utils.PlotlyJSONEncoder)

    # 5. Generate PDF Report
    current_report_path = generate_pdf_report(profile, full_metrics)

    return render_template('dashboard.html', 
                           metrics=screen_stats, 
                           sleep_events=sleep_events, 
                           social_stats=social_stats,
                           profile=profile,
                           fig_hourly_json=fig_hourly_json,
                           fig_pie_json=fig_pie_json)

@app.route('/download-report')
def download_report():
    global current_report_path
    if current_report_path and os.path.exists(current_report_path):
        return send_file(current_report_path, as_attachment=True)
    return "Report not found", 404

if __name__ == '__main__':
    app.run(debug=True)