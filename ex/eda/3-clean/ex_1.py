"""
Work with missing data in a Python notebook
lightning strike data collected by the National Oceanic and Atmospheric Association (NOAA) for the month of August 2018

Based on EDA using basic data functions with Python
https://www.coursera.org/learn/go-beyond-the-numbers-translate-data-into-insight/ungradedLab/E5TwS/annotated-follow-along-guide-work-with-missing-data-in-a-python-notebook
"""
import pandas as pd

df_1 = pd.read_csv('missing_1_slim.csv')
print(df_1.head())

df_2 = pd.read_csv('missing_2_slim.csv')
print(df_2.head())

# Left-join the two datasets
df_join = df_1.merge(df_2, how='left', on=['date', 'center_point_geom'])
print(df_join.head())
print("The describe output confirm some data is missing")
print(df_join.describe())

df_null_geo = df_join[pd.isnull(df_join.state_code)]
print(df_null_geo.shape)

# Create new df of just latitude, longitude, and number of strikes and group by latitude and longitude
top_missing = df_null_geo[['latitude', 'longitude', 'number_of_strikes_x']
].groupby(['latitude', 'longitude']
          ).sum().sort_values('number_of_strikes_x', ascending=False).reset_index()
print(top_missing.head(10))
