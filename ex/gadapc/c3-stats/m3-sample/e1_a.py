"""
Based on The Power of Statistics
https://www.coursera.org/learn/the-power-of-statistics/ungradedLab/2PYvp/annotated-follow-along-guide-sampling-distributions-with-python
"""
import pandas as pd

df = pd.read_csv('../m2-prob/education_districtwise.csv')
df = df.dropna()
df.info()

# pick 50 item w/replacement using a random state for repeatability
sampled_data = df.sample(n=50, replace=True, random_state=31208)
print(sampled_data.head())

estimate1 = sampled_data['OVERALL_LI'].mean()
print("mean on first sample:", estimate1)

estimate2 = df['OVERALL_LI'].sample(n=50, replace=True, random_state=56810).mean()
print("mean on second sample:", estimate2)

estimate_list = []
for i in range(10_000):
    estimate_list.append(df['OVERALL_LI'].sample(n=50, replace=True).mean())
estimate_df = pd.DataFrame(data={'estimate': estimate_list})

mean_sample_means = estimate_df['estimate'].mean()
print("mean on 10K samples:", mean_sample_means)

population_mean = df['OVERALL_LI'].mean()
print("population mean:", population_mean)
