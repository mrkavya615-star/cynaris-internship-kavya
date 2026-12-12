import pandas as pd

file_path = "project-1-eda/Sample - Superstore.csv"
df = pd.read_csv(file_path, encoding="latin1")

print("=== 1. DATASET DIMENSIONS ===")
print(f"Total Rows (Orders): {df.shape[0]}")
print(f"Total Columns (Features): {df.shape[1]}\n")

print("=== 2. FIRST 5 ROWS PREVIEW ===")
print(df.head(), "\n")

print("=== 3. COLUMN DATA TYPES & INFO ===")
print(df.info(), "\n")

print("=== 4. DATA QUALITY CHECK ===")
print("Missing values per column:\n", df.isnull().sum())
print(f"\nExact duplicate rows: {df.duplicated().sum()}\n")

print("=== 5. NUMERICAL SUMMARY STATISTICS ===")
print(df[["Sales", "Quantity", "Discount", "Profit"]].describe())