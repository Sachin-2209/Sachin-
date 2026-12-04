# Ex. No. 9 - Data Visualization Using Matplotlib
# Fixes:
#  * Removed the Colab-only upload; the input CSV (copied from the lab manual)
#    is created automatically if it is not present.
#  * Monthly index is converted to text in a new Series instead of modifying
#    the grouped result in place.
import os

import matplotlib.pyplot as plt
import pandas as pd

FILENAME = "experiment_9_retail_sales.csv"

SAMPLE_ROWS = [
    ("2026-01-05", "Laptop", "Electronics", "North", 3, 52000),
    ("2026-01-12", "Phone", "Electronics", "South", 8, 18000),
    ("2026-01-18", "Chair", "Furniture", "East", 6, 3500),
    ("2026-01-24", "Desk", "Furniture", "West", 4, 7200),
    ("2026-02-03", "Laptop", "Electronics", "East", 2, 52000),
    ("2026-02-10", "Phone", "Electronics", "West", 10, 18000),
    ("2026-02-16", "Chair", "Furniture", "North", 7, 3500),
    ("2026-02-25", "Desk", "Furniture", "South", 5, 7200),
    ("2026-03-04", "Laptop", "Electronics", "South", 4, 52000),
    ("2026-03-11", "Phone", "Electronics", "North", 9, 18000),
    ("2026-03-17", "Chair", "Furniture", "West", 5, 3500),
    ("2026-03-26", "Desk", "Furniture", "East", 6, 7200),
    ("2026-04-02", "Laptop", "Electronics", "West", 3, 52000),
    ("2026-04-09", "Phone", "Electronics", "East", 11, 18000),
    ("2026-04-15", "Chair", "Furniture", "South", 8, 3500),
    ("2026-04-23", "Desk", "Furniture", "North", 7, 7200),
    ("2026-05-06", "Laptop", "Electronics", "North", 5, 52000),
    ("2026-05-13", "Phone", "Electronics", "South", 12, 18000),
    ("2026-05-19", "Chair", "Furniture", "East", 9, 3500),
    ("2026-05-27", "Desk", "Furniture", "West", 8, 7200),
    ("2026-06-03", "Laptop", "Electronics", "East", 4, 52000),
    ("2026-06-10", "Phone", "Electronics", "West", 13, 18000),
    ("2026-06-18", "Chair", "Furniture", "North", 10, 3500),
    ("2026-06-26", "Desk", "Furniture", "South", 9, 7200),
]
COLUMNS = ["Date", "Product", "Category", "Region", "Units_Sold", "Unit_Price"]

if not os.path.exists(FILENAME):
    pd.DataFrame(SAMPLE_ROWS, columns=COLUMNS).to_csv(FILENAME, index=False)
    print(f"(Created sample input file: {FILENAME})\n")

# Read dataset
df = pd.read_csv(FILENAME)

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Calculate revenue
df["Revenue"] = df["Units_Sold"] * df["Unit_Price"]

print("----- RETAIL SALES DATASET -----")
print(df.head())

# Total sales analysis
print("\nTotal Units Sold:", df["Units_Sold"].sum())
print("Total Revenue: Rs.", df["Revenue"].sum())

# Monthly revenue analysis
monthly_sales = df.groupby(df["Date"].dt.to_period("M"))["Revenue"].sum()
print("\n----- MONTHLY REVENUE -----")
print(monthly_sales)

# Category-wise revenue
category_sales = df.groupby("Category")["Revenue"].sum()
print("\n----- CATEGORY-WISE REVENUE -----")
print(category_sales)

# Region-wise revenue
region_sales = df.groupby("Region")["Revenue"].sum()
print("\n----- REGION-WISE REVENUE -----")
print(region_sales)

# Visualization 1: Monthly Revenue Line Chart
months = monthly_sales.index.astype(str)
plt.figure(figsize=(9, 5))
plt.plot(months, monthly_sales.values, marker="o", linewidth=2,
         label="Monthly Revenue")
plt.title("Monthly Retail Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs.)")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

# Visualization 2: Category-wise Bar Chart
plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar", color="lightgreen", edgecolor="black")
plt.title("Category-wise Revenue Comparison")
plt.xlabel("Product Category")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

# Visualization 3: Region-wise Pie Chart
plt.figure(figsize=(7, 7))
plt.pie(region_sales, labels=region_sales.index,
        autopct="%1.1f%%", startangle=90)
plt.title("Region-wise Revenue Distribution")
plt.tight_layout()
plt.show()

# Visualization 4: Units Sold vs Revenue
plt.figure(figsize=(8, 5))
plt.scatter(df["Units_Sold"], df["Revenue"], color="red", marker="o")
plt.title("Units Sold vs Revenue")
plt.xlabel("Units Sold")
plt.ylabel("Revenue (Rs.)")
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

print("\nData Visualization Completed Successfully!")
