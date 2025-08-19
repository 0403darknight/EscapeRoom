import pandas as pd
import numpy as np
import matplotlib.pyplot as plt # type: ignore
from sklearn.ensemble import IsolationForest # type: ignore
from sklearn.preprocessing import LabelEncoder # type: ignore

# Load the data (replace 'log_data.csv' with your file path)
df = pd.read_csv('challenge1.csv')

# Convert timestamp column to datetime
df['Timestamp'] = pd.to_datetime(df['Timestamp'])

# Encode categorical features (e.g., source IP, domain)
label_encoder = LabelEncoder()
df['Source IP Encoded'] = label_encoder.fit_transform(df['Source IP'])
df['Destination Domain Encoded'] = label_encoder.fit_transform(df['Domain'])

# Create a column for the time difference (interval) between requests
df['Time Diff'] = df['Timestamp'].diff().dt.seconds.fillna(0)

# Create additional features as needed (e.g., frequency of requests per IP)
df['Source IP Count'] = df.groupby('Source IP')['Source IP'].transform('count')

# Select relevant columns for anomaly detection
features = ['Source IP Encoded', 'Destination Domain Encoded', 'Source IP Count', 'Time Diff']
X = df[features]

# Apply Isolation Forest
model = IsolationForest(contamination=0.05)  # You can adjust the contamination rate
df['Anomaly'] = model.fit_predict(X)

# -1 indicates an anomaly, 1 indicates normal
anomalies = df[df['Anomaly'] == -1]
print(anomalies)



