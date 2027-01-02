"""
Based on The Power of Statistics - Module 5 Introduction to Hypothesis Testing
https://www.coursera.org/learn/the-power-of-statistics/ungradedLab/Q5XaN/activity-explore-hypothesis-testing
"""
import pandas as pd
from scipy import stats

df = pd.read_csv('../m2-prob/c4_epa_air_quality.csv')

# explore the data frame
print(df.head())
print(df.describe())
print(df['state_name'].value_counts())

# H1: compare in California Los Angeles and the rest
ca_la = df[df['county_name'] == 'Los Angeles']
ca_other = df[(df['state_name'] == 'California') & (df['county_name'] != 'Los Angeles')]

# Null hypothesis: no difference between LA and the rest of California
result = stats.ttest_ind(a=ca_la['aqi'], b=ca_other['aqi'], equal_var=False)
print(result)

if result.pvalue < 0.05:
    # a metropolitan strategy may make sense here
    print("Reject the null hypothesis.")
