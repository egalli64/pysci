"""
Based on The Power of Statistics
https://www.coursera.org/learn/the-power-of-statistics/ungradedLab/6reGk/activity-explore-sampling
"""
import numpy as np
import pandas as pd

df = pd.read_csv('../m2-prob/c4_epa_air_quality.csv')
df = df.dropna()
print(df.head())
print(df.describe(include='all'))

population_mean = df['aqi'].mean()
print("Mean:", population_mean)

sampled_data = df.sample(n=50, replace=True, random_state=42)
print(sampled_data.head())

sample_mean = sampled_data['aqi'].mean()
print("Sample mean:", sample_mean)

estimate_list = []
for i in range(10000):
    estimate_list.append(df['aqi'].sample(n=50, replace=True).mean())

estimate_df = pd.DataFrame(data={'estimate': estimate_list})
print(estimate_df)

mean_sample_means = estimate_df['estimate'].mean()
print("Estimated means:", mean_sample_means)

standard_error = sampled_data['aqi'].std() / np.sqrt(len(sampled_data))
print("Estimated standard error:", standard_error)
