import pandas as pd
file_path = "project-1-eda/Superstore_cleaned.csv"
df = pd.read_csv(file_path)

print("=== 1. PERFORMANCE BY CATEGORY ===")
category_summary = df.groupby("Category")[["Sales", "Profit"]].sum().reset_index()
category_summary["Profit Margin (%)"] = (category_summary["Profit"] / category_summary["Sales"]) * 100
print(category_summary.sort_values(by="Profit", ascending=False).to_string(index=False), "\n")

print("=== 2. TOP 5 MOST PROFITABLE SUB-CATEGORIES ===")
subcat_summary = df.groupby("Sub-Category")[["Sales", "Profit", "Discount"]].agg({
    "Sales": "sum",
    "Profit": "sum",
    "Discount": "mean"
}).reset_index()
subcat_sorted = subcat_summary.sort_values(by="Profit", ascending=False)
print(subcat_sorted.head(5).to_string(index=False), "\n")

print("=== 3. BOTTOM 5 LEAST PROFITABLE (LOSS-MAKING) SUB-CATEGORIES ===")
print(subcat_sorted.tail(5).to_string(index=False), "\n")

print("=== 4. PERFORMANCE BY REGION ===")
region_summary = df.groupby("Region").agg(
    Total_Orders=("Order ID", "nunique"),
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Avg_Discount=("Discount", "mean")
).reset_index()
region_summary["Profit Margin (%)"] = (region_summary["Total_Profit"] / region_summary["Total_Sales"]) * 100
print(region_summary.sort_values(by="Total_Profit", ascending=False).to_string(index=False))