"""
Lightening Strikes Dataset NOAA
https://www.kaggle.com/datasets/likhari/lightening-strikes-dataset-noaa

Based on EDA structuring with Python
https://www.coursera.org/learn/go-beyond-the-numbers-translate-data-into-insight/lecture/Pf6KW/eda-structuring-with-python
"""
import pandas as pd
import seaborn as sns
from matplotlib import pyplot as plt

filename = 'noaa_18_100K.csv'
df = pd.read_csv(filename)
print(df.head())

# Convert date column to datetime
df['date'] = pd.to_datetime(df['date'])

# check if there are duplicates:
print("Duplicates?", df.shape != df.drop_duplicates().shape)

# Sort by number of strikes in descending order.
print("Sorted by strikes:")
print(df.sort_values(by='number_of_strikes', ascending=False).head())

# Identify the locations that appear most in the dataset.
print("Most popular center point")
print(df.center_point_geom.value_counts().head())

# Identify the top 20 locations with most days of lightning.
# print("Top locations")
# print(df.center_point_geom.value_counts()[:20].rename_axis('unique_values').reset_index(name='counts').head())
## .style.background_gradient())

# Create two new columns.
df['week'] = df.date.dt.isocalendar().week
df['weekday'] = df.date.dt.day_name()
print("New columns")
print(df.head())

# Calculate the mean count of lightning strikes for each weekday.
print(df[['weekday', 'number_of_strikes']].groupby(['weekday']).mean())

# Define order of days for the plot.
weekday_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

# Create boxplots of strike counts for each day of week.
# g = sns.boxplot(data=df, x='weekday', y='number_of_strikes', hue="weekday", order=weekday_order, showfliers=False)
# g.set_title('Lightning distribution per weekday (2018)')
# plt.show()

# Import other data
df_2 = pd.read_csv('noaa_slim.csv')
df_2['date'] = pd.to_datetime(df_2['date'])
print(df_2.head())

# Create a new dataframe combining 2016–2017 data with 2018 data.
union_df = pd.concat([df.drop(['weekday', 'week'], axis=1), df_2], ignore_index=True)
print(union_df.head())

union_df['year'] = union_df.date.dt.year
union_df['month'] = union_df.date.dt.month
union_df['month_txt'] = union_df.date.dt.month_name()
print(union_df.head())

# Calculate total number of strikes per year
print(union_df[['year', 'number_of_strikes']].groupby(['year']).sum())

# Calculate total lightning strikes for each month of each year.
lightning_by_month = union_df.groupby(['month_txt', 'year']).agg(
    number_of_strikes=pd.NamedAgg(column='number_of_strikes', aggfunc=sum)
).reset_index()

print(lightning_by_month.head())

# Calculate total lightning strikes for each year.
lightning_by_year = union_df.groupby(['year']).agg(
    year_strikes=pd.NamedAgg(column='number_of_strikes', aggfunc=sum)
).reset_index()

print(lightning_by_year)

# Combine `lightning_by_month` and `lightning_by_year` dataframes into single dataframe.
percentage_lightning = lightning_by_month.merge(lightning_by_year, on='year')
print(percentage_lightning.head())

# Create new `percentage_lightning_per_month` column.
percentage_lightning['percentage_lightning_per_month'] = (percentage_lightning.number_of_strikes /
                                                          percentage_lightning.year_strikes * 100.0)
print(percentage_lightning.head())

plt.figure(figsize=(10, 6))

month_order = ['January', 'February', 'March', 'April', 'May', 'June',
               'July', 'August', 'September', 'October', 'November', 'December']

sns.barplot(data=percentage_lightning, x='month_txt', y='percentage_lightning_per_month', hue='year', order=month_order)
plt.xlabel("Month")
plt.ylabel("% of lightning strikes")
plt.title("% of lightning strikes each Month (2016-2018)")
plt.show()
