
# Q4.1 - NumPy Multi-Store Sales Analysis
# Name: Harsha Sharma
# Enrollment No.: RU-25-11686

import numpy as np


# ---------------- STEP 1: GENERATE DATASET ----------------

np.random.seed(42)

stores = ["Delhi", "Mumbai", "Bangalore", "Chennai"]

# Generate 120 random sales values
sales_1d = np.random.randint(1000, 10000, 120)

print("Original 1D Array:")
print(sales_1d)

# Reshape into 30 days and 4 stores
sales = sales_1d.reshape(30, 4)

print("\n30-Day Sales Matrix (30 x 4):")
print(sales)

print("\nMatrix Shape:", sales.shape)


# ---------------- STEP 2: CREATE WEEKLY VIEW ----------------

# 30 days divided into 3 groups of 10 days
weekly_sales = sales.reshape(3, 10, 4)

print("\nWeekly Sales View (3 x 10 x 4):")
print(weekly_sales)

print("Weekly Array Shape:", weekly_sales.shape)


# ---------------- STEP 3: ROW-WISE STATISTICS ----------------

print("\n========== ROW-WISE STATISTICS ==========")

# Total sales for each day
daily_sum = np.sum(sales, axis=1)

# Average sales for each day
daily_mean = np.mean(sales, axis=1)

# Standard deviation for each day
daily_std = np.std(sales, axis=1)

# Index of store with maximum sales each day
daily_argmax = np.argmax(sales, axis=1)

print("Daily Total Sales:")
print(daily_sum)

print("\nDaily Average Sales:")
print(np.round(daily_mean, 2))

print("\nDaily Standard Deviation:")
print(np.round(daily_std, 2))

print("\nBest Performing Store Index Each Day:")
print(daily_argmax)

print("\nBest Performing Store Each Day:")
for i in range(30):
    print("Day", i + 1, ":", stores[daily_argmax[i]])


# ---------------- STEP 4: COLUMN-WISE STATISTICS ----------------

print("\n========== COLUMN-WISE STATISTICS ==========")

# Total sales for each store
store_sum = np.sum(sales, axis=0)

# Average sales for each store
store_mean = np.mean(sales, axis=0)

# Standard deviation for each store
store_std = np.std(sales, axis=0)

# Day index having maximum sales for each store
store_argmax = np.argmax(sales, axis=0)

for i in range(4):
    print("\nStore:", stores[i])
    print("Total Sales:", store_sum[i])
    print("Average Sales:", round(store_mean[i], 2))
    print("Standard Deviation:", round(store_std[i], 2))
    print("Highest Sales Day:", store_argmax[i] + 1)


# ---------------- STEP 5: ARRAY SLICING ----------------

print("\n========== ARRAY SLICING ==========")

# Extract first week (first 10 days)
first_week = weekly_sales[0]

print("\nFirst Week Sales:")
print(first_week)

# Extract second week (days 11 to 20)
second_week = weekly_sales[1]

print("\nSecond Week Sales:")
print(second_week)

# Extract third store sales for all 30 days
third_store_sales = sales[:, 2]

print("\nBangalore Store Sales for 30 Days:")
print(third_store_sales)

# Extract first 5 days for first two stores
selected_sales = sales[0:5, 0:2]

print("\nFirst 5 Days of First Two Stores:")
print(selected_sales)


# ---------------- STEP 6: BOOLEAN INDEXING AND OUTLIERS ----------------

print("\n========== OUTLIER DETECTION ==========")

# Calculate 90th percentile
percentile_90 = np.percentile(sales, 90)

print("90th Percentile:", round(percentile_90, 2))

# Boolean mask for values above 90th percentile
outlier_mask = sales > percentile_90

# Extract outlier values
outliers = sales[outlier_mask]

print("\nOutlier Values:")
print(outliers)

print("Number of Outliers:", len(outliers))


# ---------------- STEP 7: BROADCASTING ----------------

print("\n========== NUMPY BROADCASTING ==========")

# Percentage share of each store in daily total sales
daily_totals = np.sum(sales, axis=1, keepdims=True)

percentage_share = (sales / daily_totals) * 100

print("\nDaily Percentage Share of Each Store:")
print(np.round(percentage_share, 2))

# Apply different tax rates to each store
tax_rates = np.array([0.05, 0.08, 0.10, 0.12])

# Broadcasting tax rates across all 30 days
tax_amount = sales * tax_rates

print("\nTax Amount for Each Store:")
print(np.round(tax_amount, 2))

# Calculate sales including tax
sales_with_tax = sales + tax_amount

print("\nSales Including Tax:")
print(np.round(sales_with_tax, 2))


# ---------------- STEP 8: HANDLE INVALID VALUES ----------------

print("\n========== INVALID VALUE HANDLING ==========")

# Create a copy of the original dataset
sales_with_invalid = sales.astype(float).copy()

# Insert invalid values for demonstration
sales_with_invalid[2, 1] = np.nan
sales_with_invalid[5, 2] = -1
sales_with_invalid[10, 3] = np.nan

print("\nDataset Containing Invalid Values:")
print(sales_with_invalid)

# Create mask for invalid values:
# NaN, infinity and negative sales are invalid
invalid_mask = (
    ~np.isfinite(sales_with_invalid) |
    (sales_with_invalid < 0)
)

# Create masked array
masked_sales = np.ma.array(
    sales_with_invalid,
    mask=invalid_mask
)

# Calculate median for each store, ignoring masked values
column_medians = np.ma.median(masked_sales, axis=0)

print("\nMasked Median of Each Store:")
print(column_medians)

# Replace invalid values using broadcasting
cleaned_sales = np.where(
    invalid_mask,
    column_medians.data[np.newaxis, :],
    sales_with_invalid
)

print("\nCleaned Sales Dataset:")
print(cleaned_sales)

print("\nNumber of Invalid Values Replaced:",
      np.sum(invalid_mask))


# ---------------- STEP 9: FINAL SUMMARY ----------------

print("\n========== FINAL SUMMARY ==========")

print("Total Stores:", len(stores))
print("Total Days: 30")
print("Total Sales:", round(np.sum(cleaned_sales), 2))

print("\nStore-Wise Final Sales:")

for i in range(4):
    print(stores[i], ":", round(np.sum(cleaned_sales[:, i]), 2))

print("\nNumPy Sales Analysis Completed Successfully!")
