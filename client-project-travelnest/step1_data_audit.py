import os
import pandas as pd

base_dir = "client-project-travelnest"
datasets = ["da_b2b_orders", "da_product_catalogue", "da_customer_profiles"]

for name in datasets:
    csv_path = os.path.join(base_dir, f"{name}.csv")
    xls_path = os.path.join(base_dir, f"{name}.xls")
    
    if os.path.exists(csv_path):
        try:
            df = pd.read_csv(csv_path)
            used_path = csv_path
        except Exception:
            df = pd.read_excel(csv_path)
            used_path = csv_path
    else:
        df = pd.read_excel(xls_path)
        used_path = xls_path

    print("=" * 65)
    print(f"DATASET AUDIT: {name.upper()} ({used_path})")
    print("=" * 65)
    print(f"Shape: {df.shape[0]} rows x {df.shape[1]} columns")
    print(f"Exact Duplicate Rows: {df.duplicated().sum()}\n")

    audit_table = pd.DataFrame({
        "Dtype": df.dtypes,
        "Non-Null": df.notnull().sum(),
        "Null Count": df.isnull().sum(),
        "Null Rate (%)": (df.isnull().mean() * 100).round(2),
        "Unique": df.nunique()
    })
    print(audit_table.to_string(), "\n")
    print("First 3 Rows:")
    print(df.head(3).to_string(index=False), "\n")