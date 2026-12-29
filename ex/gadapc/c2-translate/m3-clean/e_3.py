"""
Address missing data

Based on EDA using basic data functions with Python
https://www.coursera.org/learn/go-beyond-the-numbers-translate-data-into-insight/ungradedLab/E5TwS/annotated-follow-along-guide-work-with-missing-data-in-a-python-notebook
"""
import pandas as pd

companies = pd.read_csv("../m2-raw/unicorn_companies.csv")
print(companies.head())
print(companies.shape)
companies.info()
print(companies.describe())

companies['Date Joined'] = pd.to_datetime(companies['Date Joined'], format="%m/%d/%y")
companies['Year_Joined'] = companies['Date Joined'].dt.year
companies['valuation_num'] = companies['Valuation'].apply(lambda x: int(x.strip('$B')))
print(companies.head())

print(companies.isna().sum())
mask = companies.isna()
mask = mask.any(axis=1)
df_missing_rows = companies[mask]
print(df_missing_rows)

cities = ['Beijing', 'San Francisco', 'London']
mask = (companies['Industry'] == 'Hardware') & (companies['City'].isin(cities)) | (
        companies['Industry'] == 'Artificial intelligence') & (companies['City'] == 'London')
df_invest = companies[mask]
print(df_invest)

national_valuations = companies.groupby(['Country/Region'])['valuation_num'].sum(
).sort_values(ascending=False).reset_index()

print(national_valuations.head())

national_valuations_no_big4 = national_valuations.iloc[4:, :]
print(national_valuations_no_big4.head())
