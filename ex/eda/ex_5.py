"""
Unicorn Companies
https://www.kaggle.com/datasets/mysarahmadbhat/unicorn-companies

Based on Structure your data
https://www.coursera.org/learn/go-beyond-the-numbers-translate-data-into-insight/ungradedLab/gr3qN/activity-structure-your-data
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

companies = pd.read_csv("unicorn_companies.csv")

print(companies.head())
print(f"Size: {companies.size}, shape: {companies.shape}")
companies.info()
print("Are there duplicates in the dataset?", companies.shape != companies.drop_duplicates().shape)

# sorted by name
print(companies.sort_values(by='Company').head(10))

# Display each unique year that occurs in the dataset
# along with the number of companies that were founded in each unique year
df_count = companies["Year Founded"].value_counts().sort_index().rename_axis("Year Founded").reset_index(name="Count")
print(df_count.head())

# Histogram of the Year Founded feature.
# plt.bar(x=df_count['Year Founded'], height=df_count['Count'])
# plt.plot()
# plt.xlabel("Year")
# plt.ylabel("Number of companies")
# plt.title("Companies by Year Founded")
# plt.show()

# Date Joined column to datetime
companies['Date Joined'] = pd.to_datetime(companies['Date Joined'], format="%m/%d/%y")

# Add a Month Joined column
companies['Month Joined'] = companies['Date Joined'].dt.month_name()

# Add a Years To Join column
companies["Years To Join"] = companies["Date Joined"].dt.year - companies["Year Founded"]
print(companies.head())

# Filter dataset by a year
companies_2021 = companies[companies["Date Joined"].dt.year == 2021]
print(companies_2021.head())

# Insert a Week Joined column
companies_2021.insert(3, "Week Joined", companies_2021["Date Joined"].dt.strftime('%Y-W%V'), True)

# Group by Week Joined
companies_by_week_2021 = companies_2021.groupby(by="Week Joined")["Company"].count().reset_index().rename(
    columns={"Company": "Company Count"})
print(companies_by_week_2021.head())

# Filter dataset by another year
companies_2020 = companies[companies["Date Joined"].dt.year == 2020]

# Concatenate the two year-based df
companies_2020_2021 = pd.concat([companies_2020, companies_2021.drop(columns="Week Joined")])
# Add a Quarter Joined column
companies_2020_2021["Quarter Joined"] = companies_2020_2021["Date Joined"].dt.to_period('Q').dt.strftime('%Y-Q%q')
# Make Valuation float
companies_2020_2021["Valuation"] = companies_2020_2021["Valuation"].str.strip("$B").astype(float)
print(companies_2020_2021.head())

# Group by Quarter Joined, aggregate by average Funding
companies_by_quarter_2020_2021 = companies_2020_2021.groupby(by="Quarter Joined")[
    "Valuation"].mean().reset_index().rename(columns={"Valuation": "Average Valuation"})
print(companies_by_quarter_2020_2021.head())

# month_order = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
#                "November", "December"]
#
# sns.boxplot(data=companies, x='Month Joined', hue='Month Joined', y='Years To Join', order=month_order,
#             showfliers=False)
# plt.title('Distribution of years to become unicorn based on month joined')
# plt.xticks(rotation=45, horizontalalignment='right')
# plt.show()


# bar plot for the average number of years it took companies to reach unicorn status wrt when they were founded
# plt.figure(figsize=(10, 6))
# sns.barplot(data=companies, x="Year Founded", hue="Year Founded", y="Years To Join", errorbar=('ci', False))
# plt.title("Bar plot of years to join with respect to year founded")
# plt.xlabel("Year founded")
# plt.ylabel("Years to join unicorn status")
# plt.xticks(rotation=45, horizontalalignment='right')
# plt.show()

# bar plot for the number of companies that joined per interval in a given year
# plt.figure(figsize=(10, 5))
# plt.bar(data=companies_by_week_2021, x='Week Joined', height='Company Count')
# plt.plot()
# plt.xlabel("Week number")
# plt.ylabel("Number of companies")
# plt.title("Number of companies that became unicorns per week in 2021")
# plt.xticks(rotation=45, horizontalalignment='right', fontsize=8)
# plt.show()

# Create a grouped bar plot.
companies_by_quarter_2020_2021['Quarter Number'] = companies_by_quarter_2020_2021['Quarter Joined'].str[-2:]
companies_by_quarter_2020_2021['Year Joined'] = companies_by_quarter_2020_2021['Quarter Joined'].str[:4]

plt.figure(figsize=(10, 5))

sns.barplot(data=companies_by_quarter_2020_2021, x='Quarter Number', y='Average Valuation', hue='Year Joined')
plt.plot()
plt.xlabel("Quarter number")
plt.ylabel("Average valuation (billions of dollars)")
plt.title("Average valuation of companies that became unicorns per quarter in 2020 vs. 2021")
plt.show()
