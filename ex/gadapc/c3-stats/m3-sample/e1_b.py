"""
Based on The Power of Statistics
https://www.coursera.org/learn/the-power-of-statistics/ungradedLab/2PYvp/annotated-follow-along-guide-sampling-distributions-with-python
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

df = pd.read_csv('../m2-prob/education_districtwise.csv')
df = df.dropna()

estimate_list = []
for i in range(10_000):
    estimate_list.append(df['OVERALL_LI'].sample(n=50, replace=True).mean())
estimate_df = pd.DataFrame(data={'estimate': estimate_list})

mean_sample_means = estimate_df['estimate'].mean()
print("mean on 10K samples:", mean_sample_means)

population_mean = df['OVERALL_LI'].mean()
print("population mean:", population_mean)

plt.hist(estimate_df['estimate'], bins=25, density=True, alpha=0.4,
         label="histogram of sample means of 10000 random samples")
x_min, x_max = plt.xlim()
x = np.linspace(x_min, x_max, 100)  # generate a grid of 100 values from x_min to x_max.
p = stats.norm.pdf(x, mean_sample_means, stats.tstd(estimate_df['estimate']))
plt.plot(x, p, 'k', linewidth=2, label='normal curve from central limit theorem')
plt.axvline(x=population_mean, color='g', linestyle='solid', label='population mean')
plt.axvline(x=estimate_list[0], color='r', linestyle='--', label='sample mean of the first random sample')
plt.axvline(x=mean_sample_means, color='b', linestyle=':', label='mean of sample means of 10000 random samples')
plt.title("Sampling distribution of sample mean")
plt.xlabel('sample mean')
plt.ylabel('density')
plt.legend(bbox_to_anchor=(1.04, 1))
plt.show()
