import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
#Load the dataset
file_name = "cleaned_superstore.csv"
if not Path(file_name).exists():
    raise FileNotFoundError("Cleaned_superstore.csv was not found. " "Place this script in the same folder as your cleaned dataset.")
df = pd.read_csv(file_name)

#Check required columns
required_columns = ["Order Date", "Sales", "Profit", "Quantity", "Category", "Sub-Category", "Region", "Customer ID", "Product Name"]
missing_columns = [col for col in required_columns if col not in df.columns]

if missing_columns:
    raise ValueError(f"Missing required columns:{missing_columns}")

#Prepare data types
df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")

for col in ["Sales", "Profit", "Quantity"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

#Remove rows that cannot be used in the main analysis
df = df.dropna(subset=["Order Date", "Sales", "Profit", "Quantity"])

#Create an output folder
output_folder = Path("analysis_output")
output_folder.mkdir(exist_ok=True)

print("\n========== DATASET OVERVIEW ==========")
print("Number of records:", len(df))
print("NUmber of columns:", len(df.columns))
print("\nFirst five records:")
print(df.head())

#====================================================
# 2. KEY BUSINESS METRICS
#====================================================

total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
total_orders = df['Order ID'].count()
total_customers = df['Customer ID'].nunique()
total_products = df['Product Name'].nunique()
average_sales = df['Sales'].mean()
average_profit = df['Profit'].mean()
loss_records = df[df['Profit'] < 0].shape[0]

metrics = pd.DataFrame({
    "Metric": [
        "Total Sales",
        "Total Profit",
        "Total Records",
        "Unique Customers",
        "Unique Products",
        "Average Sales per Record",
        "Average Profit per Record",
        "Records with Negative Profit"
    ],
    "Value": [
        total_sales,
        total_profit,
        total_orders,
        total_customers,
        total_products,
        average_sales,
        average_profit,
        loss_records
    ]
})

print("\n========== KEY BUSINESS METRICS ==========")
print(metrics.to_string(index=False))

metrics.to_csv(output_folder /
    "business_metrics.csv", index=False)

#====================================================
# 3. SALES BY CATEGORY
#====================================================
category_sales = (df.groupby("Category")["Sales"].sum().sort_values(ascending=False).reset_index())
print("\n========== SALES BY CATEGORY ==========")
print(category_sales)
category_sales.to_csv(output_folder / "sales_by_category.csv", index=False)

#====================================================
# 4. PROFIT BY CATEGORY
#====================================================
category_profit = (df.groupby("Category")["Profit"].sum().sort_values(ascending=False).reset_index())
print("\n========== PROFIT BY CATEGORY ==========")
print(category_profit)
category_profit.to_csv(output_folder / "profit_by_category.csv", index=False)

#====================================================
# 5. SALES BY REGION
#====================================================
region_sales = (df.groupby("Region")["Sales"].sum().sort_values(ascending=False).reset_index())
print("\n========== SALES BY REGION ==========")
print(region_sales)
region_sales.to_csv(output_folder / "sales_by_region.csv", index=False)

#====================================================
# 6. PROFIT BY SUB-CATEGORY
#====================================================
subcategory_profit = (df.groupby("Sub-Category")["Profit"].sum().sort_values(ascending=False).reset_index())
print("\n========== PROFIT BY SUB-CATEGORY ==========")
print(subcategory_profit)
subcategory_profit.to_csv(output_folder / "profit_by_subcategory.csv", index=False)

#====================================================
# 7. TOP 10 PRODUCTS BY SALES
#====================================================
top_products = (df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10).reset_index())
print("\n========== TOP 10 PRODUCTS ==========")
print(top_products)
top_products.to_csv(output_folder / "top_10_products.csv", index=False)

#====================================================
# 8. TOP 10 CUSTOMERS BY SALES
#====================================================
top_customers = (df.groupby("Customer ID")["Sales"].sum().sort_values(ascending=False).head(10).reset_index())
print("\n========== TOP 10 CUSTOMERS ==========")
print(top_customers)
top_customers.to_csv(output_folder / "top_10_customers.csv", index=False)

#====================================================
# 9. MONTHLY SALES TREND
#====================================================
df["Month"] = df["Order Date"].dt.to_period("M").astype(str)
monthly_sales = (df.groupby("Month")["Sales"].sum().reset_index())
print("\n========== MONTHLY SALES ==========")
print(monthly_sales)
monthly_sales.to_csv(output_folder / "monthly_sales.csv", index=False)

#====================================================
# 10. CREATE CHARTS
#====================================================
# Chart 1: Sales by Category
plt.figure(figsize=(9, 5))
plt.bar(category_sales["Category"], category_sales["Sales"], color='blue')
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.grid(axis='y', linestyle='-', linewidth=0.7, alpha=0.7, color='black')
plt.show()
plt.savefig(output_folder / "sales_by_category.png")
plt.close()

# Chart 2: Profit by Region
region_profit = (df.groupby("Region")["Profit"].sum().sort_values(ascending=False).reset_index())
plt.figure(figsize=(9, 5))
plt.bar(region_profit["Region"], region_profit["Profit"], color='orange')
plt.title("Total Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")
plt.tight_layout()
plt.grid(axis='y', linestyle='-', linewidth=0.7, alpha=0.7, color='black')
plt.show()
plt.savefig(output_folder / "profit_by_region.png")
plt.close()

# Chart 3: Monthly Sales Trend
plt.figure(figsize=(12, 5))
plt.plot(
    monthly_sales["Month"],
    monthly_sales["Sales"],
    marker='o',
    color='green',
    linestyle='-'
)
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.grid(linestyle='-', linewidth=0.7, alpha=0.7, color='black')
plt.show()
plt.savefig(output_folder / "monthly_sales_trend.png")
plt.close()

# Chart 4: Profit by Sub-Category
plt.figure(figsize=(12, 6))
plt.barh(
    subcategory_profit["Sub-Category"],
    subcategory_profit["Profit"],
    color='purple'
)
plt.title("Profit by Sub-Category")
plt.xlabel("Profit")
plt.ylabel("Sub-Category")
plt.tight_layout()
plt.grid(axis='x', linestyle='-', linewidth=0.7, alpha=0.7, color='black')
plt.show()
plt.savefig(output_folder / "profit_by_subcategory.png")
plt.close()

print("\n========== ANALYSIS COMPLETED ==========")
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Unique Customers:", total_customers)
print("Analysis files saved in:", output_folder)
print("Four charts have been generated")