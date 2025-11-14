import requests #extracting real time data 
import pandas as pd
import json

url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_month.geojson" # USGS API for earthquakes in the past 30 days

response = requests.get(url)

try: # Safe JSON parsing
    data = json.loads(response.text)
except json.JSONDecodeError:
    print("Error: Could not parse JSON from USGS feed.")
    data = None

if data:
    earthquakes = []
    for feature in data['features']:
        properties = feature['properties']
        geometry = feature['geometry']
        longitude, latitude, _ = geometry['coordinates']
        
        if 8 <= latitude <= 37 and 68 <= longitude <= 97:  # India coordinates
            if "India" in properties['place']:
                earthquakes.append({
                    'Place': properties['place'],
                    'Magnitude': properties['mag'],
                    'Time': pd.to_datetime(properties['time'], unit='ms'),
                    'Longitude': longitude,
                    'Latitude': latitude
                })

    df_earthquakes_india = pd.DataFrame(earthquakes)

    print(df_earthquakes_india)
else:
    print("No data available.")

import matplotlib.pyplot as plt #Data Preprocessing
import seaborn as sns

df_earthquakes_india = df_earthquakes_india.dropna(subset=['Magnitude'])
df_earthquakes_india['Day'] = df_earthquakes_india['Time'].dt.day

def risk_level(mag): # Risk Level based on Magnitude
    if mag >= 5.5: 
        return 'High'
    elif mag >= 4.5:
        return 'Medium'
    else:
        return 'Low'

df_earthquakes_india['Risk'] = df_earthquakes_india['Magnitude'].apply(risk_level)

plt.figure(figsize=(6,4)) #EDA #Magnitude distribution
sns.histplot(df_earthquakes_india['Magnitude'], bins=10, kde=True, color='orange')
plt.title("Magnitude Distribution in India (Past 30 days)")
plt.xlabel("Magnitude")
plt.ylabel("Frequency")
plt.show()

plt.figure(figsize=(6,4)) # Count of earthquakes by Risk Level
sns.countplot(x='Risk', data=df_earthquakes_india, palette='Reds')
plt.title("Earthquakes by Risk Level")
plt.show()

from sklearn.ensemble import RandomForestClassifier #random forest classifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

X = df_earthquakes_india[['Magnitude']] #features: Magnitude

le = LabelEncoder() # Target: Risk Level (High, Medium, Low)
y = le.fit_transform(df_earthquakes_india['Risk'])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42) # Split Data

rf = RandomForestClassifier(n_estimators=100, random_state=42) # Train Random Forest Classifier
rf.fit(X_train, y_train)

df_earthquakes_india['Predicted_Risk'] = le.inverse_transform(rf.predict(X)) # Predict Risk Levels

for index, row in df_earthquakes_india.iterrows(): # Alert System (Example)
    if row['Predicted_Risk'] == 'High':
        print(f"ALERT! High-risk earthquake in {row['Place']} | Magnitude: {row['Magnitude']} | Time: {row['Time']}")

import smtplib #email alert system 
from email.mime.text import MIMEText

sender_email = "ew6907669@gmail.com"        # Email Setup
receiver_email = "kambojr070@gmail.com" 
password = "aygl iuka ixfl ldqj"               

for index, row in df_earthquakes_india.iterrows(): # Send Email Alerts for High and Medium-risk events
    if row['Predicted_Risk'] in ['High', 'Medium']:
        body = f"ALERT! {row['Predicted_Risk']} risk earthquake in {row['Place']} | Magnitude: {row['Magnitude']} | Time: {row['Time']}"
        msg = MIMEText(body)
        msg['Subject'] = "Earthquake Alert"
        msg['From'] = sender_email
        msg['To'] = receiver_email

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, password)
            server.sendmail(sender_email, receiver_email, msg.as_string())
        
        print(f"Email alert sent for {row['Place']} | Magnitude: {row['Magnitude']} | Risk: {row['Predicted_Risk']}")

import time
#This loop automatically checks your predicted earthquake data 
#every 30 minutes and sends email alerts for 
#any new High or Medium risk events, while avoiding duplicate notifications.
sent_alerts = set()  # store unique IDs like "Place_Time"

while True:
    try:
        # Loop through your existing Predicted_Risk dataframe
        for index, row in df_earthquakes_india.iterrows():
            unique_id = f"{row['Place']}_{row['Time']}"
            if unique_id not in sent_alerts and row['Predicted_Risk'] in ['High', 'Medium']:
                # Compose email
                body = f"ALERT! {row['Predicted_Risk']} risk earthquake in {row['Place']} | Magnitude: {row['Magnitude']} | Time: {row['Time']}"
                msg = MIMEText(body)
                msg['Subject'] = "Earthquake Alert"
                msg['From'] = sender_email
                msg['To'] = receiver_email

                with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                    server.login(sender_email, password)
                    server.sendmail(sender_email, receiver_email, msg.as_string())

                print(f"Email alert sent for {row['Place']} | Risk: {row['Predicted_Risk']}")
                sent_alerts.add(unique_id)

    except Exception as e:
        print("Error during alert process:", e)

    # Wait 30 minutes before next check
    time.sleep(1800)






