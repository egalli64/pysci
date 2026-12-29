"""
Based on The Power of Statistics
https://www.coursera.org/learn/the-power-of-statistics/lecture/loR42/work-with-probability-distributions-in-python
"""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('education_districtwise.csv')

# no need of dropping N/A, they are correctly skipped in histograms
# df = df.dropna()

plt.hist(df['OVERALL_LI'])
plt.show()
