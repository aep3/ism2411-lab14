# Data Quality Issues:
# 1. Customer ID has 362 missing values (7.54%).
# 2. Region has 111 missing values (2.31%).
# 3. Quantity Sold has 94 missing values (1.96%).


import pandas as pd

# Exercise 1: Inspect the data
print("---exercise 1---")
df = pd.read_csv("data/messy_sales.csv")

print("--- Data Information ---")
df.info()

print("\n--- Missing Values ---")
print(df.isnull().sum())

# Exercise 2: Standardize column names
print("---exercise 2---")
df.columns = df.columns.str.lower().str.replace(" ", "_")

print("\n--- Updated Column Names ---")
print(df.columns.tolist())