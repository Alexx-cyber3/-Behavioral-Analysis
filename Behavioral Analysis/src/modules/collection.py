import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def simulate_device_connection():
    """Simulates connecting to an Android device."""
    return True, "Device 'Pixel_6_Pro' connected via ADB (Simulated)"

def collect_usage_stats(days=7):
    """
    Simulates the collection of App Usage Statistics (UsageStatsManager).
    Returns a DataFrame.
    """
    apps = ['com.instagram.android', 'com.whatsapp', 'com.facebook.katana', 
            'com.google.android.youtube', 'com.android.chrome', 'com.twitter.android',
            'com.google.android.gm', 'com.netflix.mediaclient']
    
    data = []
    end_time = datetime.now()
    start_time = end_time - timedelta(days=days)
    
    current_time = start_time
    while current_time < end_time:
        # Simulate random app usage sessions
        app = random.choice(apps)
        duration_min = random.randint(1, 60)
        
        # Add some "late night" bias for simulation
        if current_time.hour >= 23 or current_time.hour < 5:
             if random.random() > 0.7: # 30% chance of usage at night
                 data.append({
                    'timestamp': current_time,
                    'package_name': app,
                    'duration_seconds': duration_min * 60,
                    'event_type': 'MOVE_TO_FOREGROUND'
                })
        else:
            # Normal day usage
            if random.random() > 0.3:
                data.append({
                    'timestamp': current_time,
                    'package_name': app,
                    'duration_seconds': duration_min * 60,
                    'event_type': 'MOVE_TO_FOREGROUND'
                })
        
        current_time += timedelta(minutes=random.randint(10, 120))
        
    return pd.DataFrame(data)

def collect_call_logs(days=7):
    """Simulates Call Log extraction."""
    data = []
    end_time = datetime.now()
    start_time = end_time - timedelta(days=days)
    
    current_time = start_time
    while current_time < end_time:
        if random.random() > 0.8: # Occasional calls
            duration = random.randint(10, 300)
            call_type = random.choice(['INCOMING', 'OUTGOING', 'MISSED', 'REJECTED'])
            data.append({
                'timestamp': current_time,
                'number': f"+1555{random.randint(100000, 999999)}",
                'duration': duration,
                'type': call_type
            })
        current_time += timedelta(hours=random.randint(1, 6))
        
    return pd.DataFrame(data)
