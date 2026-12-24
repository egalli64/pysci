"""
Based on Compute descriptive statistics with Python
https://www.coursera.org/learn/the-power-of-statistics/lecture/66jFw/compute-descriptive-statistics-with-python
"""
import pandas as pd

df = pd.read_csv('education_districtwise.csv')
print(df.head())

# describe the overall literacy
print(df["OVERALL_LI"].describe())

# describe on categorical data
print(df["STATNAME"].describe())

range_overall_li = df['OVERALL_LI'].max() - df['OVERALL_LI'].min()
print("Overall literacy range:", range_overall_li)
