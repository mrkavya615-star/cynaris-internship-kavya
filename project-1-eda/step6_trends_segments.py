import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("project-1-eda/superstore_cleaned.csv")
df["Order Date"] = pd.to_datetime(df["Order Date"])

df["Order Year"] = df["Order Date"].dt.year
df["Order Month"] = df["Order Date"].dt.month
df["Month Name"] = df["Order Date"].dt.strftime("%b")

print("=== 1. YEARLY SALES & PROFIT PERFORMANCE ===")
yearly_summary = df.groupby("Order Year")[["Sales", "Profit"]].sum().reset_index()
yearly_summary["Profit Margin (%)"] = (yearly_summary["Profit"] / yearly_summary["Sales"]) * 100
print(yearly_summary.to_string(index=False), "\n")

print("=== 2. MONTHLY SEASONALITY (JAN - DEC) ===")
monthly_summary = (
    df.groupby(["Order Month", "Month Name"])[["Sales", "Profit"]]
    .sum()
    .reset_index()
    .sort_values("Order Month")
)
print(monthly_summary[["Month Name", "Sales", "Profit"]].to_string(index=False), "\n")

print("=== 3. PERFORMANCE BY CUSTOMER SEGMENT ===")
segment_summary = df.groupby("Segment").agg(
    Total_Orders=("Order ID", "nunique"),
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Avg_Discount=("Discount", "mean")
).reset_index()
segment_summary["Profit Margin (%)"] = (segment_summary["Total_Profit"] / segment_summary["Total_Sales"]) * 100
print(segment_summary.sort_values(by="Total_Profit", ascending=False).to_string(index=False))

plt.figure(figsize=(10, 5))
plt.plot(monthly_summary["Month Name"], monthly_summary["Sales"], marker="o", linewidth=2, label="Total Sales ($)", color="#1f77b4")
plt.plot(monthly_summary["Month Name"], monthly_summary["Profit"], marker="s", linewidth=2, label="Total Profit ($)", color="#2ca02c")
plt.title("Superstore Seasonality: Monthly Sales vs. Profit", fontsize=13, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Amount ($)")
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()
plt.savefig("project-1-eda/chart3_monthly_sales_trend.png", dpi=300)
plt.close()

print("\nSaved Chart 3 successfully: project-1-eda/chart3_monthly_sales_trend.png")