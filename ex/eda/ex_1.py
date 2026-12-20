"""
Lightening Strikes Dataset NOAA
https://www.kaggle.com/datasets/likhari/lightening-strikes-dataset-noaa

Based on EDA using basic data functions with Python
https://www.coursera.org/learn/go-beyond-the-numbers-translate-data-into-insight/lecture/4k4Vg/eda-using-basic-data-functions-with-python)
"""
import pandas as pd
import matplotlib.pyplot as plt

# Read in the 2018 lightning strike dataset - see the Kaggle link provided on top
filename = 'lightening_strikes_1K.csv'
df = pd.read_csv(filename, usecols=["date", "number_of_strikes"])
print("Data frame head:\n", df.head())

print("The data frame shape:", df.shape)
print("Data frame info:")
df.info()

# Convert date column to datetime
df['date'] = pd.to_datetime(df['date'])

# Calculate days with most lightning strikes.
df_2 = df.groupby(by=['date'], as_index=False).sum().sort_values(by='number_of_strikes', ascending=False)
print("Most strikes:\n", df_2.head())

# Create `month` and `month_txt` columns
df['month'] = df['date'].dt.month
df["month_txt"] = df["date"].dt.month_name().str.slice(stop=3)
print("Adding month columns:\n", df.sample(n=5))

# Calculate total number of strikes per month
monthly_strikes = df.groupby(["month", "month_txt"])["number_of_strikes"].sum().reset_index()
monthly_strikes = monthly_strikes.sort_values(by="number_of_strikes", ascending=False)
print(monthly_strikes)

# Create a new helper dataframe for plotting.
df_by_month = monthly_strikes.sort_values(by="month")
print(df_by_month)

plt.bar(x=df_by_month['month_txt'], height=df_by_month['number_of_strikes'], label="Number of strikes")
plt.plot()

plt.xlabel("Months(2018)")
plt.ylabel("Number of lightning strikes")
plt.title("Number of lightning strikes in 2018 by months")
plt.legend()
plt.show()
