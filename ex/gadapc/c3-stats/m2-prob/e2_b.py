"""
Based on The Power of Statistics
https://www.coursera.org/learn/the-power-of-statistics/ungradedLab/qLUgb/activity-explore-probability-distributions
"""
import pandas as pd
from scipy import stats

# AQI is Air Quality Index
data = pd.read_csv("modified_c4_epa_air_quality.csv", index_col=0)
print(data.head())
print(data.shape)

# here we are interested in the aqi series
aqi = data["aqi_log"]
mean = aqi.mean()
stddev = aqi.std()
print("Aqi mean and std dev:", mean, stddev)

# 1-stddev range
lower_limit = mean - 1 * stddev
upper_limit = mean + 1 * stddev

x = ((aqi >= lower_limit) & (aqi <= upper_limit)).mean()
print("mean in 1 std range:", x)

# 2-stddev range
lower_limit = mean - 2 * stddev
upper_limit = mean + 2 * stddev

x = ((aqi >= lower_limit) & (aqi <= upper_limit)).mean()
print("mean in 2 std range:", x)

# 3-stddev range
lower_limit = mean - 3 * stddev
upper_limit = mean + 3 * stddev

x = ((aqi >= lower_limit) & (aqi <= upper_limit)).mean()
print("mean in 1 std range:", x)

# Z-score
data['Z_SCORE'] = stats.zscore(aqi)
print(data.head())

print("Outliers")
print(data[(data['Z_SCORE'] > 3) | (data['Z_SCORE'] < -3)])
