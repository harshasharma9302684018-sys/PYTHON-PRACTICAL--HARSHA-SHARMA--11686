
# Pandas Practical: Sales Data Analysis and Data Cleaning
# Name: Harsha Sharma
# Enrollment No.: RU-25-11686

import pandas as pd
import numpy as np


# ---------------- STEP 1: CREATE SALES DATAFRAME ----------------

data = {
    "Order_ID": [
        "O101", "O102", "O103", "O104", "O105",
        "O106", "O107", "O108", "O109", "O110",
        "O111", "O112", "O113", "O114", "O115",
        "O116"
    ],

    "Date": [
        "2026-12-01", "2026-12-02", "2026-12-03",
        "2026-12-04", "2026-12-05", "2026-12-06",
        "2026-12-07", "2026-12-08", "2026-12-09",
        "2026-12-10", "2026-12-11", "2026-12-12",
        "2026-12-13", "2026-12-14", "2026-12-15",
        "2026-12-16"
    ],

    "Region": [
        "North", "South", "East", "West",
        "North", "South", "East", "West",
        "North", "South", "East", "West",
        "North", "South", "East", "West"
    ],

    "Category": [
        "Electronics", "Clothing", "Grocery", "Electronics",
        "Clothing", "Grocery", "Electronics", "Clothing",
        "Grocery", "Electronics", "Clothing", "Grocery",
        "Electronics", "Clothing", "Grocery", "Electronics"
    ],

    "Product": [
        "Laptop", "Shirt", "Rice", "Mobile",
        "Jeans", "Wheat", "Tablet", "Jacket",
        "Sugar", "Headphones", "Shoes", "Oil",
        "Camera", "T-shirt", "Pulses", "Keyboard"
    ],

    "Units_Sold": [
        5, 10, np.nan, 8, 12, 15, 6, 9,
        20, 7, 11, 14, 4, 13, 18, 10
    ],

    "Unit_Price": [
        50000, 800, 60, np.nan, 1200, 45,
        25000, 2000, 50, 1500, 1800, 140,
        30000, 700, 100, 900
    ]
}

df = pd.DataFrame(data)

# Introduce additional missing values
df.loc[2, "Product"] = np.nan
df.loc[5, "Region"] = np.nan
df.loc[8, "Category"] = np.nan
df.loc[10, "Date"] = np.nan

print("----- ORIGINAL DATAFRAME -----")
print(df)


# ---------------- STEP 2: ADD TWO DUPLICATE ROWS ----------------

# Add copies of two existing records
df = pd.concat(
    [df, df.iloc[[1, 5]]],
    ignore_index=True
)

print("\n----- DATAFRAME WITH DUPLICATES -----")
print(df)

print("\nTotal Rows Before Cleaning:", len(df))


# ---------------- STEP 3: REMOVE DUPLICATES ----------------

df.drop_duplicates(inplace=True)

print("\n----- AFTER REMOVING DUPLICATES -----")
print(df)

print("Total Rows After Cleaning:", len(df))


# ---------------- STEP 4: HANDLE MISSING VALUES ----------------

print("\n----- MISSING VALUES BEFORE IMPUTATION -----")
print(df.isnull().sum())

# Impute numerical columns using median
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Impute categorical columns using mode
categorical_columns = ["Region", "Category", "Product", "Date"]

for column in categorical_columns:
    df[column] = df[column].fillna(
        df[column].mode()[0]
    )

# Convert Date column into datetime format
df["Date"] = pd.to_datetime(df["Date"])

print("\n----- DATAFRAME AFTER IMPUTATION -----")
print(df)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())


# ---------------- STEP 5: CALCULATE TOTAL SALES ----------------

# Extract individual Series
units = df["Units_Sold"]
prices = df["Unit_Price"]

# Series arithmetic with index alignment
df["Total_Sales"] = units.mul(prices)

print("\n----- SALES CALCULATION -----")
print(df[["Order_ID", "Units_Sold", "Unit_Price", "Total_Sales"]])

print("\nTotal Sales Revenue: Rs.", df["Total_Sales"].sum())


# ---------------- STEP 6: FILTER USING LOC ----------------

print("\n----- LOC FILTERING -----")

# Select transactions from North region
north_sales = df.loc[
    df["Region"] == "North",
    ["Order_ID", "Product", "Units_Sold", "Total_Sales"]
]

print(north_sales)

# Select transactions with sales greater than Rs. 10,000
high_sales = df.loc[
    df["Total_Sales"] > 10000,
    ["Order_ID", "Region", "Product", "Total_Sales"]
]

print("\nHigh Value Transactions:")
print(high_sales)


# ---------------- STEP 7: FILTER USING ILOC ----------------

print("\n----- ILOC FILTERING -----")

# Display first five rows
print(df.iloc[0:5])

# Display first five rows and selected columns
print("\nSelected Rows and Columns:")
print(df.iloc[0:5, 0:4])


# ---------------- STEP 8: GROUP BY REGION ----------------

print("\n----- REGION-WISE SALES SUMMARY -----")

region_summary = df.groupby("Region").agg(
    Total_Units=("Units_Sold", "sum"),
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Transaction_Count=("Order_ID", "count")
)

print(region_summary)


# ---------------- STEP 9: GROUP BY CATEGORY ----------------

print("\n----- CATEGORY-WISE SALES SUMMARY -----")

category_summary = df.groupby("Category").agg(
    Total_Units=("Units_Sold", "sum"),
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Transaction_Count=("Order_ID", "count")
)

print(category_summary)


# ---------------- STEP 10: GROUP BY REGION AND CATEGORY ----------------

print("\n----- REGION AND CATEGORY SUMMARY -----")

combined_summary = df.groupby(
    ["Region", "Category"]
).agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Transaction_Count=("Order_ID", "count")
)

print(combined_summary)


# ---------------- STEP 11: DESCRIPTIVE STATISTICS ----------------

print("\n----- DESCRIPTIVE STATISTICS -----")

print(df.describe())


# ---------------- STEP 12: FINAL RESULT ----------------

print("\n----- FINAL SALES DATAFRAME -----")
print(df)

print("\nTotal Transactions:", len(df))
print("Total Sales Revenue: Rs.", round(df["Total_Sales"].sum(), 2))
print("\nSales Data Analysis Completed Successfully!")
