"""
Unicorn Companies
https://www.kaggle.com/datasets/mysarahmadbhat/unicorn-companies

Based on Discover what is in your dataset
https://www.coursera.org/learn/go-beyond-the-numbers-translate-data-into-insight/ungradedLab/eNAZD/exemplar-discover-what-is-in-your-dataset
"""
import pandas as pd
import matplotlib.pyplot as plt

companies = pd.read_csv("unicorn_slim.csv")

print(companies.head())
print(f"Size: {companies.size}, shape: {companies.shape}")
companies.info()
print(companies.describe())

# Convert Date Joined to a date
companies['Date Joined'] = pd.to_datetime(companies['Date Joined'], format="%m/%d/%y")
companies.info()

# add a 'Year Joined' column
companies['Year Joined'] = companies['Date Joined'].dt.year
companies.head()

# Prepare data for plotting
companies['Delta'] = companies['Year Joined'] - companies['Year Founded']
delta = companies.groupby(companies["Industry"].str.title(), as_index=False, sort=False).agg(max_delta=("Delta", "max"))

plt.bar(x=delta['Industry'], height=delta['max_delta'], label="Max Years")
plt.plot()

plt.xlabel("Industry")
plt.xticks(rotation=45, ha="right")
plt.ylabel("Max Years to Unicorn")
plt.title("Time to reach unicorn status")
plt.subplots_adjust(bottom=0.50)

plt.show()
