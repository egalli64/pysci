"""
Based on The Power of Statistics - Module 5 Introduction to Hypothesis Testing
https://www.coursera.org/learn/the-power-of-statistics/ungradedLab/Q5XaN/activity-explore-hypothesis-testing
"""
import pandas as pd
from scipy import stats

df = pd.read_csv('../m2-prob/c4_epa_air_quality.csv')

# H2: Compare NY with Ohio
ny = df[df['state_name'] == 'New York']
ohio = df[df['state_name'] == 'Ohio']

result = stats.ttest_ind(a=ny['aqi'], b=ohio['aqi'], alternative='less', equal_var=False)
print(result)

if result.pvalue < 0.05:
    # at the 5% significance level New York has a lower mean AQI than Ohio
    print("Reject the null hypothesis.")
