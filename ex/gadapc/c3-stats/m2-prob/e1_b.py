"""
Based on The Power of Statistics
https://www.coursera.org/learn/the-power-of-statistics/lecture/loR42/work-with-probability-distributions-in-python
"""
import pandas as pd
from scipy import stats

df = pd.read_csv('education_districtwise.csv')

# N/A would cause troubles 
df = df.dropna()
df.info()

# here we are interested in the literacy series
literacy = df['OVERALL_LI']

mean = literacy.mean()
stddev = literacy.std()
print("Literacy rate mean and std dev:", mean, stddev)

# 1-stddev range
lower_limit = mean - 1 * stddev
upper_limit = mean + 1 * stddev

x = ((literacy >= lower_limit) & (literacy <= upper_limit)).mean()
print("mean in 1 std range:", x)

# 2-stddev range
lower_limit = mean - 2 * stddev
upper_limit = mean + 2 * stddev

x = ((literacy >= lower_limit) & (literacy <= upper_limit)).mean()
print("mean in 2 std range:", x)

# 3-stddev range
lower_limit = mean - 3 * stddev
upper_limit = mean + 3 * stddev

x = ((literacy >= lower_limit) & (literacy <= upper_limit)).mean()
print("mean in 3 std range:", x)

# Z-score
df['Z_SCORE'] = stats.zscore(literacy)
print(df.head())

print("Outliers")
print(df[(df['Z_SCORE'] < -3) | (df['Z_SCORE'] > 3)])
