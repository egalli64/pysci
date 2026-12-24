"""
Based on Compute descriptive statistics with Python
https://www.coursera.org/learn/the-power-of-statistics/lecture/66jFw/compute-descriptive-statistics-with-python
"""
import numpy as np
import pandas as pd

# AQI is Air Quality Index
epa_data = pd.read_csv("c4_epa_air_quality.csv", index_col=0)
print(epa_data.head())

print(epa_data.describe())

print("Describe state_name")
print(epa_data["state_name"].describe())

print("AQI mean:", np.mean(epa_data["aqi"]))
print("AQI median:", np.median(epa_data["aqi"]))
print("AQI min:", np.min(epa_data["aqi"]))
print("AQI max:", np.max(epa_data["aqi"]))
print("AQI standard deviation:", np.std(epa_data["aqi"]))