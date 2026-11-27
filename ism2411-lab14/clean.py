
# Reflection
#
# 1. Which cleaning decision felt most ambiguous?
# Filling missing values felt the most ambiguous because using the
# average does not always represent what the missing value actually was.
# With real data, I would want more information about why the values
# were missing and whether the average was a reasonable replacement.
#
# 2. Would someone understand my cleaning decisions?
# Yes, my comments explain why I dropped rows missing essential order
# information, filled missing quantities with the mean, and removed
# the 9,999 placeholder values. I also explained why negative revenues
# were kept because they represent customer returns.
#
# 3. What surprised me about the dataset?
# I was surprised by how many data quality problems were in the original
# dataset. I found missing values, duplicate rows, invalid dates, and
# unrealistic quantities. I also learned that negative revenue can be
# meaningful because it represents customer returns.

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

# Exercise 3: Handle missing values
print("---exercise 3---")
# Drop rows that are missing an order ID or order date
before = len(df)
df = df.dropna(subset=["order_id", "order_date"])
print("\nRows dropped:", before - len(df))

# Fill missing quantities with the average quantity
df["quantity_sold"] = pd.to_numeric(df["quantity_sold"], errors="coerce")
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

print("\nRemaining missing values:")
print(df.isnull().sum())

# Exercise 4: Fix data types
# Convert order_date to datetime and count invalid dates
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("\nInvalid dates:", df["order_date"].isna().sum())

# Remove dollar signs and commas, then convert unit_price to float
df["unit_price"] = df["unit_price"].str.replace(r"[$,]", "", regex=True).astype(float)

# Convert quantity_sold to integers
df["quantity_sold"] = df["quantity_sold"].astype(int)

# Calculate revenue for each order
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

# Display data types
print("\n--- Exercise 4: Data Types ---")
print(df.dtypes)

# Exercise 5: Check duplicates

print("\n--- Exercise 5 ---")

print("Duplicate rows:", df.duplicated().sum())

# Remove duplicate rows so orders are not counted twice
df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)

# Exercise 6: Describe

print("\n--- Exercise 6 ---")

print(df.describe())
print(df.describe().to_string())
# Suspicious statistics:
# 1. Negative revenue may represent customer returns, so these rows are kept.
# 2. A quantity of 9999 is an invalid placeholder, not a real order.
# 3. The mean quantity is much higher than the median because of unusually large values.

# Remove rows with the invalid quantity placeholder.
df = df[df["quantity_sold"] != 9999]

print("Shape after removing invalid quantities:", df.shape)

# Exercise 7: Save cleaned data

# Save the cleaned DataFrame to a CSV file
df.to_csv("data/clean_sales.csv", index=False)

# Reload the CSV and inspect the data
cleaned_df = pd.read_csv("data/clean_sales.csv")

print("\n--- Exercise 7: Reloaded Data ---")
cleaned_df.info()

# Reload again, this time converting order_date to datetime
cleaned_df = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

print("\n--- Data Types After Parsing Dates ---")
print(cleaned_df.dtypes)