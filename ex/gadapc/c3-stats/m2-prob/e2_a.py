"""
Based on The Power of Statistics
https://www.coursera.org/learn/the-power-of-statistics/ungradedLab/qLUgb/activity-explore-probability-distributions
"""
import pandas as pd
import matplotlib.pyplot as plt

# AQI is Air Quality Index
data = pd.read_csv("modified_c4_epa_air_quality.csv", index_col=0)

plt.hist(data["aqi_log"])
plt.show()

