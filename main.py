# Q1. Load the dataset
# Write a Python program to:
# Import Pandas.
import pandas as pd
# Read covid_data.csv.
# Store the dataset in a DataFrame called df.
df=pd.read_csv("covid_data.csv")
# Display the first 5 rows.
print(df.head())
# Q2. Explore the dataset
# Write a program to display:
# First 10 rows.
# Last 5 rows.
# Number of rows and columns.
# All column names.
print(df.head(10))
print(df.tail(5))
print(df.shape)
print(df.columns)
# Q3. Dataset information
# Use the appropriate Pandas functions to:
# Display the information about the dataset.
print(df.describe)
# Display the data types of each column.
print(df.dtypes)
# Find the total number of records.
print(len(df))
# Q4. Missing values
# Write a program to:
# Check whether the dataset contains missing values.
print(df.isnull().sum())
# Count missing values in each column.
print(df.columns.isnull().sum())
# Display the total number of missing values.
print(df.isnull().values.any())
# Q5. Select columns
# Display only the following columns:
# Country_Region
print(df[["Country_Region","Confirmed","Recovered","Deaths"]])
# Confirmed
# print(df["Confirmed"])
# # # Recovered
# print(df["Recovered"])
# # # # Deaths
# print(df["Deaths"])