import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("project-1-eda/superstore_cleaned.csv")

subcat_profit = df.groupby("Sub-Category")["Profit"].sum().sort_values()
colors = ["#d9534f" if val < 0 else "#2b7bba" for val in subcat_profit.values]

plt.figure(figsize=(10, 6))
plt.barh(subcat_profit.index, subcat_profit.values, color=colors)
plt.axvline(0, color="black", linewidth=0.8)
plt.title("Total Profit by Product Sub-Category (Red = Net Loss)", fontsize=13, fontweight="bold")
plt.xlabel("Total Profit ($)", fontsize=11)
plt.ylabel("Sub-Category", fontsize=11)
plt.tight_layout()
plt.savefig("project-1-eda/chart1_profit_by_subcategory.png", dpi=300)
plt.close()

region_df = df.groupby("Region")[["Sales", "Profit"]].sum().sort_values(by="Sales", ascending=False)
region_df.plot(kind="bar", figsize=(8, 5), color=["#4a90e2", "#50b83c"])
plt.title("Total Sales vs. Total Profit by Region", fontsize=13, fontweight="bold")
plt.xlabel("Region", fontsize=11)
plt.ylabel("Amount ($)", fontsize=11)
plt.xticks(rotation=0)
plt.legend(["Total Sales", "Total Profit"])
plt.tight_layout()
plt.savefig("project-1-eda/chart2_sales_profit_by_region.png", dpi=300)
plt.close()

print("Charts saved successfully!")