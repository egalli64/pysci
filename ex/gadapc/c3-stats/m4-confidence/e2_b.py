"""
Based on The Power of Statistics - Module 4 Confidence Interval
https://www.coursera.org/learn/the-power-of-statistics/ungradedLab/iwDD8/activity-explore-confidence-intervals
"""
import pandas as pd
import numpy as np
from scipy import stats

df = pd.read_csv('../m2-prob/c4_epa_air_quality.csv')

# we are interested just in California
aqi_ca = df[df['state_name'] == 'California']
sample_mean = aqi_ca['aqi'].mean()
print("Sample mean:", sample_mean)

# calculate CI in the hard way
confidence_level = 0.95
z_value = 1.96
standard_error = aqi_ca['aqi'].std() / np.sqrt(aqi_ca.shape[0])
margin_of_error = standard_error * z_value

upper_ci_limit = sample_mean + margin_of_error
lower_ci_limit = sample_mean - margin_of_error
print("CI interval:", lower_ci_limit, upper_ci_limit)

# calculate CI with SciPy
estimated_standard_error = stats.sem(aqi_ca['aqi'])
ci = stats.norm.interval(confidence=0.95, loc=sample_mean, scale=estimated_standard_error)
print(f"0.95 confidence interval: [{ci[0]}, {ci[1]}]")

ci2 = stats.t.interval(confidence=0.95, df=len(aqi_ca) - 1, loc=sample_mean, scale=estimated_standard_error)
print(f"0.95 confidence interval: [{ci2[0]}, {ci2[1]}] (more cautious)")
