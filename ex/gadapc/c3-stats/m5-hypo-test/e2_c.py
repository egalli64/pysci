"""
Based on The Power of Statistics - Module 5 Introduction to Hypothesis Testing
https://www.coursera.org/learn/the-power-of-statistics/ungradedLab/Q5XaN/activity-explore-hypothesis-testing
"""
import pandas as pd
from scipy import stats

df = pd.read_csv('../m2-prob/c4_epa_air_quality.csv')

# H3: A new policy will affect states with a 10+ mean AQI. Will Michigan be affected by it?
michigan = df[df['state_name'] == 'Michigan']

result = stats.ttest_1samp(michigan['aqi'], 10, alternative='greater')
print(result)

if result.pvalue > 0.05:
    # Michigan would most likely not be affected by the new policy
    print("Fail to reject the null hypothesis")
