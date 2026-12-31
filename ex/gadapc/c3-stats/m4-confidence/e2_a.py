"""
Based on The Power of Statistics - Module 4 Confidence Interval
https://www.coursera.org/learn/the-power-of-statistics/ungradedLab/iwDD8/activity-explore-confidence-intervals
"""
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('../m2-prob/c4_epa_air_quality.csv')

# we are interested just in these states, actually
rre_states = ['California', 'Florida', 'Michigan', 'Ohio', 'Pennsylvania', 'Texas']
aqi_rre = df[df['state_name'].isin(rre_states)]

print(aqi_rre.groupby(['state_name']).agg({"aqi": "mean", "state_name": "count"}))

sns.boxplot(x=aqi_rre["state_name"],y=aqi_rre["aqi"])
plt.show()