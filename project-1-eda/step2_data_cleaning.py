import pandas as pd

# 1. Load raw data
df = pd.read_csv("project-1-eda/Sample - Superstore.csv", encoding="latin1")
initial_rows = len(df)

# 2. Remove exact duplicate rows (if any)
df = df.drop_duplicates().copy()
print(f"Rows before deduplication: {initial_rows} | Rows after: {len(df)}")

# 3. Convert Order Date and Ship Date from text to datetime
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# 4. Feature Engineering: Create new business columns
df["Order Year"] = df["Order Date"].dt.year
df["Order Month"] = df["Order Date"].dt.to_period("M").astype(str)
df["Shipping Days"] = (df["Ship Date"] - df["Order Date"]).dt.days
df["Profit Margin (%)"] = (df["Profit"] / df["Sales"]) * 100

# 5. Verify new columns and save cleaned dataset
print("\n=== NEW ENGINEERED COLUMNS PREVIEW ===")
print(df[["Order Date", "Ship Date", "Shipping Days", "Sales", "Profit", "Profit Margin (%)"]].head())

print(f"\nAverage Shipping Time: {df['Shipping Days'].mean():.2f} days")
print(f"Total Loss-Making Orders (Profit < 0): {(df['Profit'] < 0).sum()} out of {len(df)} orders")

df.to_csv("project-1-eda/superstore_cleaned.csv", index=False)
print("\nSaved cleaned dataset to: project-1-eda/superstore_cleaned.csv")