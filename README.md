📌 Problem Statement

Earthquakes cause devastating loss of life and property with little to no warning. This project analyses real-time seismic data to identify high-risk geographic regions, study patterns in earthquake frequency and magnitude, and implement an automated alert system to notify users in danger zones.

📂 Dataset

Source: Real-time earthquake data (USGS Earthquake API / Kaggle seismic dataset)
Features include: Latitude, longitude, magnitude, depth, location name, timestamp, alert level
Scope: Global seismic events

🛠️ Tools & Libraries

Category      Tools
Language      Python 3
Data Analysis Pandas, NumPy
Visualisation Matplotlib, Seaborn
Environment   VS Code

1. Data Cleaning & Preprocessing

Parsed timestamp into date, hour, and year features
Removed duplicate event entries from API ingestion
Filtered out low-magnitude events (< 2.5) for meaningful analysis
Handled missing depth and location values

3. Risk Zone Identification

Classified regions into Low / Medium / High risk based on:

Earthquake frequency in last 12 months
Average magnitude
Shallow event ratio
Mapped high-risk zones geographically

4. ⚡ Automated Email Alert System
Built a Python-based alert system that:
Monitors incoming seismic data for events above magnitude threshold (e.g. 5.0+)
Checks if the event location falls within a registered user's risk zone
Automatically sends an email alert to registered users in that zone
Uses Python's smtplib and email libraries — no external API needed

💡 Key Insights

Depth matters more than magnitude for damage prediction — shallow quakes are far more destructive
Ring of Fire regions (Japan, Indonesia, Chile, Pacific US coast) need the highest alert sensitivity
Repeating patterns in some fault zones suggest predictable seismic cycles — useful for preparedness planning
The alert system demonstrates how real-time data + automation can directly save lives with minimal infrastructure

📁 Project Structure
earthquake-risk-analysis/
│
├── data/
│   └── earthquake_data.csv
│
├── notebooks/
│   └── earthquake_analysis.ipynb
│
├── earthquake_analysis.py
├── alert_system.py
└── README.md

🚀 How to Run
# 1. Clone the repo
git clone https://github.com/riya34-k/earthquake-risk-analysis.git

# 2. Install dependencies
pip install pandas numpy matplotlib seaborn

# 3. Run the analysis
python earthquake_analysis.py

# 4. Configure and run the alert system
# Add your email credentials in alert_system.py
python alert_system.py
