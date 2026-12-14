import pandas as pd

# Load our cleaned dataset
df = pd.read_csv("project-1-eda/superstore_cleaned.csv")

# 1. Sales & Profit by Category
print("=== 1. CATEGORY PERFORMANCE ===")
cat_summary = df.groupby("Category")[["Sales", "Profit"]].sum().sort_values(by="Profit", ascending=False)
cat_summary["Profit Margin (%)"] = (cat_summary["Profit"] / cat_summary["Sales"]) * 100
print(cat_summary.round(2), "\n")

# 2. Top 5 Most Profitable vs Bottom 5 Loss-Making Sub-Categories
print("=== 2. SUB-CATEGORY PROFITABILITY (TOP 5 & BOTTOM 5) ===")
subcat_summary = df.groupby("Sub-Category")[["Sales", "Profit"]].sum().sort_values(by="Profit", ascending=False)
print("Top 5 Profitable Sub-Categories:\n", subcat_summary.head(5).round(2))
print("\nBottom 5 Sub-Categories (Lowest/Negative Profit):\n", subcat_summary.tail(5).round(2), "\n")

# 3. Regional Performance
print("=== 3. REGIONAL SALES & PROFIT ===")
region_summary = df.groupby("Region")[["Sales", "Profit"]].sum().sort_values(by="Profit", ascending=False)
region_summary["Profit Margin (%)"] = (region_summary["Profit"] / region_summary["Sales"]) * 100
print(region_summary.round(2), "\n")

# 4. Impact of Discount Levels on Average Profit
print("=== 4. DISCOUNT LEVEL VS. AVERAGE PROFIT ===")
df["Discount Bucket"] = pd.cut(
    df["Discount"],
    bins=[-0.01, 0.0, 0.20, 0.50, 1.0],
    labels=["No Discount (0%)", "Low (1%-20%)", "Medium (21%-50%)", "High (51%-80%)"]
)
discount_impact = df.groupby("Discount Bucket", observed=False)[["Sales", "Profit"]].agg(
    Order_Count=("Sales", "count"),
    Avg_Sales=("Sales", "mean"),
    Avg_Profit=("Profit", "mean"),
    Total_Profit=("Profit", "sum")
)
print(discount_impact.round(2))