import pandas as pd

def clean_usage_data(df):
    """Preprocesses usage stats data."""
    if df.empty:
        return df
    
    # Ensure dataframe copy
    df = df.copy()
    
    # Convert timestamp to datetime
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    # Ensure duration is numeric
    df['duration_seconds'] = pd.to_numeric(df['duration_seconds'], errors='coerce').fillna(0)
    
    # Extract hour and date for analysis
    df['hour'] = df['timestamp'].dt.hour
    df['date'] = df['timestamp'].dt.date
    df['day_name'] = df['timestamp'].dt.day_name()
    
    # Categorize apps
    def categorize(package):
        package = str(package).lower()
        if any(x in package for x in ['instagram', 'facebook', 'twitter', 'social', 'tiktok', 'snapchat']):
            return 'Social Media'
        elif any(x in package for x in ['whatsapp', 'messenger', 'telegram', 'signal']):
            return 'Communication'
        elif any(x in package for x in ['youtube', 'netflix', 'spotify', 'disney', 'prime']):
            return 'Entertainment'
        elif any(x in package for x in ['chrome', 'browser', 'safari', 'opera']):
            return 'Browsing'
        else:
            return 'Productivity/Other'
            
    df['category'] = df['package_name'].apply(categorize)
    return df

def clean_call_logs(df):
    """Preprocesses call logs."""
    if df.empty:
        return df
    df = df.copy()
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['duration'] = pd.to_numeric(df['duration'], errors='coerce').fillna(0)
    df['hour'] = df['timestamp'].dt.hour
    return df
