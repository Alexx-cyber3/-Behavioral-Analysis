# Behavioral and Emotional Profiling of Mobile Users Using Artifacts

## Synopsis
The objective of the project "Behavioral and Emotional Profiling of Mobile Users Using Artifacts" is to analyze mobile user behavior by examining usage artifacts collected from Android devices. Even after data deletion or application removal, mobile devices retain indirect artifacts such as usage logs, timestamps, and activity records. These artifacts are collected and analyzed to understand overall user behavior patterns. The system performs analysis in a secure and ethical manner without altering device integrity.

## Project Overview
This project consists of four important modules:
1. **Artifact Collection:** Extracts usage logs and activity artifacts from the device.
2. **Data Preprocessing:** Cleans and correlates multiple artifacts to gain meaningful insights.
3. **Behavioral Analysis:** Identifies usage patterns based on frequency, duration, and time of activity.
4. **Emotional Profiling:** Categorizes users into normal, high engagement, stress-indicated, addictive, or suspicious behavior.
5. **Report Generation:** Generates a structured report that assists investigators in understanding user behavior effectively.

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the application:
   ```bash
   python app.py
   ```
3. Open your browser and go to `http://127.0.0.1:5000`
