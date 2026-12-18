# Q1. Load the dataset
# Write a Python program to:
# Import Pandas.
import pandas as pd
import matplotlib.pyplot as plt
# Read covid_data.csv.
# Store the dataset in a DataFrame called df.
df=pd.read_csv("covid_data.csv")
# Display the first 5 rows.
# print(df.head())
# # Q2. Explore the dataset
# # Write a program to display:
# # First 10 rows.
# # Last 5 rows.
# # Number of rows and columns.
# # All column names.
# print(df.head(10))
# print(df.tail(5))
# print(df.shape)
# print(df.columns)
# # Q3. Dataset information
# # Use the appropriate Pandas functions to:
# # Display the information about the dataset.
# print(df.describe)
# # Display the data types of each column.
# print(df.dtypes)
# # Find the total number of records.
# print(len(df))
# # Q4. Missing values
# # Write a program to:
# # Check whether the dataset contains missing values.
# print(df.isnull().sum())
# # Count missing values in each column.
# print(df.columns.isnull().sum())
# # Display the total number of missing values.
# print(df.isnull().values.any())
# # Q5. Select columns
# # Display only the following columns:
# # Country_Region
# print(df[["Country_Region","Confirmed","Recovered","Deaths"]])
# # Confirmed
# # print(df["Confirmed"])
# print(df[["Confirmed"]])
# # # # Recovered
# # print(df["Recovered"])
# # # # # Deaths
# # print(df["Deaths"])
# # List the column names and check each column’s data type.
# print(df.columns.tolist())
# # Find the number of missing values in each column.
# print(df.columns.isnull().sum())
# # How many unique countries are in Country_Region?
# print(df["Country_Region"].nunique())
# # Which rows have missing values in Province_State?
# print(df[df["Province_State"].isna()])
# # Convert Last_Update from Unix milliseconds into a readable datetime. What date and time does it represent?
# print(df["Last_Update"].head()) #*
# # What are the total confirmed cases, recovered cases, deaths, and active cases across all rows?
# total=["Confirmed","Recovered","Deaths","Active"]
# print(df[total].sum())
# # Which 10 rows have the most confirmed cases?
# print(df.sort_values("Confirmed",ascending=False).head(10))
# # Which 10 countries have the most deaths? First group the data by country.
# print(df.sort_values("Deaths",ascending=False).head(10))
# Create a bar chart of confirmed cases for the 10 highest-case rows.
top10cases=df.nlargest(10, "Confirmed").copy()

top10cases["Label"]=top10cases["Province_State"].fillna(top10cases["Country_Region"])
plt.figure(figsize=(12,6))
plt.bar(top10cases["Label"],top10cases["Confirmed"])
plt.xticks(rotation=45, ha="right")
plt.ylabel("Confirmed")
plt.title("Top 10 Cases with ")
plt.tight_layout()
plt.show()

# Create a bar chart of the 5 rows with the highest confirmed case#
top5=df.nlargest(5, "Confirmed")
plt.bar(top5["Country_Region"],top5["Confirmed"])
plt.show()

# Create a histogram of confirmed cases.# 
plt.hist(df["Confirmed"])
plt.xlabel("Confirmed Cases")
plt.ylabel("Frequency")
plt.show()
# Plot the top 10 countries by deaths as a horizontal bar chart.
# Make a histogram of confirmed cases. Does the distribution look symmetric or skewed?
# Create a bar chart of confirmed cases for the 10 highest-case rows.
# Make a histogram of confirmed cases. Does the distribution look symmetric or skewed?
# Create a scatter plot of confirmed cases versus deaths. Add axis labels and a title.
# Make a scatter plot of confirmed cases versus recovered cases. Color the points by death rate.
# Plot the 10 countries with the highest recovery rates. Exclude countries with fewer than 1,000 confirmed cases.
# Create a bar chart comparing confirmed, recovered, deaths, and active cases for one selected country.
# Plot latitude against longitude and color points by confirmed cases. What geographic patterns do you notice?
# Create a scatter plot of confirmed cases versus deaths. Add axis labels and a title.
# x=df["Confirmed"]
# y=df["Deaths"]
# plt.scatter(x,y,color="black",s=30,marker=".",label="Scatter Plot")
# plt.xlabel("X")
# plt.ylabel("Y")
# plt.title("Scatter Plot")
# plt.legend()
# plt.show()
