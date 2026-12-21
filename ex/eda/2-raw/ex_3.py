"""
Lightening Strikes Dataset NOAA
https://www.kaggle.com/datasets/likhari/lightening-strikes-dataset-noaa

Based on EDA date string manipulations with Python
https://www.coursera.org/learn/go-beyond-the-numbers-translate-data-into-insight/lecture/0GjvK/date-string-manipulations-with-python
"""
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from pandas.core.series import Series
import seaborn as sns

filename = 'noaa_slim.csv'
df = pd.read_csv(filename, usecols=["date", "number_of_strikes"])
print(df.head())

# Convert date column to datetime
df['date'] = pd.to_datetime(df['date'])

# Create four new columns
df['week'] = df['date'].dt.strftime('%Y-W%V')  # 2018-W28
df['month'] = df['date'].dt.strftime('%Y-%m')  # 2018-07
df['quarter'] = df['date'].dt.to_period('Q').dt.strftime('%Y-Q%q')  # 2018-Q3
df['year'] = df['date'].dt.strftime('%Y')  # 2018
print(df.head())
df.info()

# new data frame by grouping
df_by_week_2018 = df[df['year'] == '2018'].groupby('week').sum(numeric_only=True).reset_index()
print(df_by_week_2018.head())

# Plot a bar graph of weekly strike totals in 2018
plt.figure(figsize=(10, 5))
plt.bar(x=df_by_week_2018['week'], height=df_by_week_2018['number_of_strikes'])
plt.plot()
plt.xlabel("Week number")
plt.ylabel("Number of lightning strikes")
plt.title("Number of lightning strikes per week (2018)")
plt.xticks(rotation=45, fontsize=8)
plt.subplots_adjust(bottom=0.2)

plt.show()

###
print("Plot the number of quarterly lightning strikes")

df_by_quarter = df['number_of_strikes'].div(1_000_000)
print(df_by_quarter.head())

# Group 2016-2018 data by quarter and sum.
df_by_quarter = df.groupby(['quarter']).sum(numeric_only=True).reset_index()

# Format as text, in millions.
scale = 1_000  # for the full dataset will be 1_000_000
df_by_quarter['number_of_strikes_formatted'] = df_by_quarter['number_of_strikes'].div(scale).round(1).astype(str) + 'M'

print(df_by_quarter.head())


def add_labels(x: Series, y: Series, labels: Series) -> None:
    """Iterates over data and plots text labels above each bar of bar graph."""
    for i in range(len(x)):
        plt.text(i, y[i], labels[i], ha='center', va='bottom')


plt.figure(figsize=(15, 5))
plt.bar(x=df_by_quarter['quarter'], height=df_by_quarter['number_of_strikes'])
add_labels(df_by_quarter['quarter'], df_by_quarter['number_of_strikes'], df_by_quarter['number_of_strikes_formatted'])
plt.plot()
plt.xlabel('Quarter')
plt.ylabel('Number of lightning strikes')
plt.title('Number of lightning strikes per quarter (2016-2018)')
plt.show()

# Create two new columns.
df_by_quarter['quarter_number'] = df_by_quarter['quarter'].str[-2:]
df_by_quarter['year'] = df_by_quarter['quarter'].str[:4]
df_by_quarter.head()

plt.figure(figsize=(15, 5))
p = sns.barplot(data=df_by_quarter, x='quarter_number', y='number_of_strikes', hue='year')
for b in p.patches:
    if isinstance(b, Rectangle) and b.get_height() >= 0:
        p.annotate(str(round(b.get_height() / 1000000, 1)) + 'M',
                   xy=(b.get_x() + b.get_width() / 2., b.get_height() + 1.2e6),
                   ha='center', va='bottom', xytext=(0, -12), textcoords='offset points')
plt.xlabel("Quarter")
plt.ylabel("Number of lightning strikes")
plt.title("Number of lightning strikes per quarter (2016-2018)")
plt.show()
