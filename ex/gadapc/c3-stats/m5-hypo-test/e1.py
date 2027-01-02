"""
Based on The Power of Statistics - Module 5 Introduction to Hypothesis Testing
https://www.coursera.org/learn/the-power-of-statistics/ungradedLab/FURqV/annotated-follow-along-guide-use-python-to-conduct-a-hypothesis-test
"""
import pandas as pd
from scipy import stats

df = pd.read_csv('../m2-prob/education_districtwise.csv')
df = df.dropna()

# here we are only interested in STATE21 and STATE28
state21 = df[df['STATNAME'] == "STATE21"]
state28 = df[df['STATNAME'] == "STATE28"]

# simulate random sampling
sampled_state21 = state21.sample(n=20, replace=True, random_state=13490)
sampled_state28 = state28.sample(n=20, replace=True, random_state=39103)

# the sample means
mean_21 = sampled_state21['OVERALL_LI'].mean()
mean_28 = sampled_state28['OVERALL_LI'].mean()
print(f"The mean for the two sampled states: {mean_21:.3f}, {mean_28:.3f}")

# Conduct a hypothesis test
result = stats.ttest_ind(a=sampled_state21['OVERALL_LI'], b=sampled_state28['OVERALL_LI'], equal_var=False)
print("p-value is:", result.pvalue)
if result.pvalue < .05:
    print("The null hypothesis is rejected.")
