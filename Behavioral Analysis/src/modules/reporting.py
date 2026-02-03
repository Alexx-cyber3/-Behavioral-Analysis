from fpdf import FPDF
import os

class ReportGenerator(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Mobile User Behavioral & Emotional Profile Report', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 10, title, 0, 1, 'L', 1)
        self.ln(4)

    def chapter_body(self, body):
        self.set_font('Arial', '', 12)
        self.multi_cell(0, 10, body)
        self.ln()

def generate_pdf_report(profile_data, behavior_metrics, filename="User_Profile_Report.pdf"):
    pdf = ReportGenerator()
    pdf.add_page()
    
    # Section 1: Executive Summary
    pdf.chapter_title("1. Emotional & Behavioral Profile")
    pdf.chapter_body(f"Profile Category: {profile_data['profile_category']}")
    pdf.chapter_body(f"Risk Score: {profile_data['risk_score']}/10")
    
    if profile_data['indicators']:
        pdf.chapter_body("Key Behavioral Indicators:")
        for ind in profile_data['indicators']:
            pdf.cell(10) # Indent
            pdf.cell(0, 10, f"- {ind}", 0, 1)
        pdf.ln()
            
    # Section 2: Usage Statistics
    pdf.chapter_title("2. Usage Statistics")
    pdf.chapter_body(f"Average Daily Screen Time: {behavior_metrics.get('avg_daily_hours', 0)} hours")
    pdf.chapter_body(f"Peak Usage Hour: {behavior_metrics.get('peak_hour', 'N/A')}:00")
    pdf.chapter_body(f"Sleep Disruption Events: {behavior_metrics.get('sleep_disruption_events', 0)}")
    
    # Save
    output_path = os.path.join("data", filename)
    pdf.output(output_path)
    return output_path
