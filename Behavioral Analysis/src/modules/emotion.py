def profile_user(behavior_metrics):
    """
    Categorizes user behavior based on analyzed metrics.
    Categories: Normal, High Engagement, Stress-Indicated, Addictive, Suspicious
    """
    avg_usage = behavior_metrics.get('avg_daily_hours', 0)
    sleep_disruption_count = behavior_metrics.get('sleep_disruption_events', 0)
    social_hours = behavior_metrics.get('social_media_hours', 0)
    total_calls = behavior_metrics.get('total_calls', 0)
    
    profile = "Normal"
    risk_score = 0
    indicators = []
    
    # Rule-based Profiling
    
    # 1. Addiction Indicators
    if avg_usage > 6:
        risk_score += 2
        indicators.append("Excessive Daily Screen Time (> 6 hours)")
    if social_hours > 4:
        risk_score += 1
        indicators.append("High Social Media Reliance")
        
    # 2. Stress/Sleep Indicators
    if sleep_disruption_count > 5: # More than 5 late night sessions in the period
        risk_score += 3
        indicators.append("Significant Sleep Disruption (Late Night Activity)")
        
    # 3. Isolation Indicators
    if total_calls < 5 and social_hours > 3:
        risk_score += 1
        indicators.append("Potential Social Isolation (High Social Media, Low Calls)")
        
    # Determine Category
    if risk_score >= 5:
        profile = "Addictive Behavior / High Stress"
    elif risk_score >= 3:
        profile = "Stress-Indicated / High Engagement"
    elif risk_score >= 1:
        profile = "Moderate Engagement"
    else:
        profile = "Normal User Behavior"
        
    return {
        'profile_category': profile,
        'risk_score': risk_score,
        'indicators': indicators
    }
