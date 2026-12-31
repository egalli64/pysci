"""
Based on The Power of Statistics - Module 4 Confidence Interval
https://www.coursera.org/learn/the-power-of-statistics/ungradedLab/TuFNL/annotated-follow-along-guide-confidence-intervals-with-python
"""
import pandas as pd
from scipy import stats

df = pd.read_csv('../m2-prob/education_districtwise.csv')
df = df.dropna()

sample_size = 50
sampled_data = df.sample(n=sample_size, replace=True, random_state=31208)
print(sampled_data.head())

sample_mean = sampled_data['OVERALL_LI'].mean()
# by hand
# estimated_standard_error = sampled_data['OVERALL_LI'].std() / np.sqrt(sampled_data.shape[0])
# let do the job to SciPy
estimated_standard_error = stats.sem(sampled_data['OVERALL_LI'])
print(f"Sample mean: {sample_mean}, estimated standard error: {estimated_standard_error}")

# confidence level @ 0.95
# assuming to have a good standard error estimation
ci = stats.norm.interval(confidence=0.95, loc=sample_mean, scale=estimated_standard_error)
print(f"0.95 confidence interval: [{ci[0]}, {ci[1]}]")

# expecting a not-so-good standard error estimation
ci2 = stats.t.interval(confidence=0.95, df=sample_size - 1, loc=sample_mean, scale=estimated_standard_error)
print(f"0.95 confidence interval: [{ci2[0]}, {ci2[1]}] (more cautious)")

# confidence level @ 0.99
# assuming to have a good standard error estimation
ci = stats.norm.interval(confidence=0.99, loc=sample_mean, scale=estimated_standard_error)
print(f"0.95 confidence interval: [{ci[0]}, {ci[1]}]")

# expecting a not-so-good standard error estimation
ci2 = stats.t.interval(confidence=0.99, df=sample_size - 1, loc=sample_mean, scale=estimated_standard_error)
print(f"0.95 confidence interval: [{ci2[0]}, {ci2[1]}] (more cautious)")
