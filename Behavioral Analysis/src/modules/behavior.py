import pandas as pd

def analyze_screen_time(df):
    """Calculates daily screen time and total usage."""
    if df.empty:
        return {}
        
    daily_usage = df.groupby('date')['duration_seconds'].sum() / 3600 # hours
    avg_daily_usage = daily_usage.mean()
    
    # Peak usage hours
    peak_hour = df['hour'].mode()[0]
    
    return {
        'avg_daily_hours': round(avg_daily_usage, 2),
        'total_hours': round(daily_usage.sum(), 2),
        'peak_hour': peak_hour,
        'daily_breakdown': daily_usage
    }

def analyze_sleep_disruption(df):
    """Identifies usage during sleep hours (11 PM - 5 AM)."""
    if df.empty:
        return 0
        
    # Filter for late night hours (23, 0, 1, 2, 3, 4, 5)
    sleep_hours = [23, 0, 1, 2, 3, 4, 5]
    late_usage = df[df['hour'].isin(sleep_hours)]
    
    return len(late_usage)

def analyze_social_isolation(call_df, usage_df):
    """Analyzes communication patterns."""
    if call_df.empty:
        total_calls = 0
    else:
        total_calls = len(call_df)
        
    # Check social media usage vs actual calls
    social_apps = usage_df[usage_df['category'] == 'Social Media']
    social_time = social_apps['duration_seconds'].sum() / 3600
    
    return {
        'total_calls': total_calls,
        'social_media_hours': round(social_time, 2)
    }
