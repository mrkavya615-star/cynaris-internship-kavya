import pandas as pd
import numpy as np

# 1. CREATE MESSY RAW DATASET (missing values, duplicates, typos, outliers & bad dtypes)
raw_data = {
    "Order ID":[101,102,103,104,105,106,107,102,108,109],
    "Order Date": [
        "2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08", "2026-01-09",
        "2026-01-10", "2026-01-11", "2026-01-06", "2026-01-12", "2026-01-13"
    ],
    "Customer Region": [
        " north ", "SOUTH", "East ", "west", "North",
        np.nan, "south ", "SOUTH", "EAST", "West "
    ],
    "Category": [
        "Electronics", "clothing ", "ELECTRONICS", "Home Decor", "Clothing",
        "electronics", np.nan, "clothing ", "Home Decor", "Clothing"
    ],
    "Units Sold": [10, 25, np.nan, 18, 30, 12, 22, 25, 15, 28],
    "Unit Price": [500.0, 40.0, 520.0, np.nan, 45.0, 480.0, 42.0, 40.0, 120.0, 9500.0],
    "Daily Sensor Temp": [22.5, np.nan, 23.1, 24.0, np.nan, 23.8, 24.2, np.nan, 23.5, 23.9]
}

df_raw = pd.DataFrame(raw_data)

# Capture BEFORE metrics
before_rows, before_cols = df_raw.shape
before_total_nulls = int(df_raw.isnull().sum().sum())
before_dups = int(df_raw.duplicated().sum())

print("=== BEFORE CLEANING ===")
print(f"Shape: {before_rows} rows x {before_cols} cols | Total Nulls: {before_total_nulls} | Duplicates: {before_dups}")
print("Nulls per column:\n", df_raw.isnull().sum(), "\n")

def clean_dataset(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    cleaned = df.copy()
    stats = {}

    # A. Normalise column names (lowercase + underscores)
    cleaned.columns = [col.strip().lower().replace(" ", "_") for col in cleaned.columns]

    # B. Drop exact duplicate rows
    cleaned = cleaned.drop_duplicates().reset_index(drop=True)

    # C. Standardise inconsistent string values (strip whitespace + Title Case)
    for str_col in ["customer_region", "category"]:
        cleaned[str_col] = cleaned[str_col].astype("string").str.strip().str.title()

    # D. Cast date columns to datetime
    cleaned["order_date"] = pd.to_datetime(cleaned["order_date"])

    # E. Imputation strategies:
    # - Median for numeric skewed/general columns (units_sold, unit_price)
    cleaned["units_sold"] = cleaned["units_sold"].fillna(cleaned["units_sold"].median())
    cleaned["unit_price"] = cleaned["unit_price"].fillna(cleaned["unit_price"].median())
    # - Mode for categorical columns (customer_region, category)
    cleaned["customer_region"] = cleaned["customer_region"].fillna(cleaned["customer_region"].mode()[0])
    cleaned["category"] = cleaned["category"].fillna(cleaned["category"].mode()[0])
    # - Forward-fill for time-series sensor column (daily_sensor_temp)
    cleaned["daily_sensor_temp"] = cleaned["daily_sensor_temp"].ffill()

    # F. Detect and cap outliers using IQR method on unit_price
    q1 = cleaned["unit_price"].quantile(0.25)
    q3 = cleaned["unit_price"].quantile(0.75)
    iqr = q3 - q1
    lower_bound = max(0.0, q1 - 1.5 * iqr)
    upper_bound = q3 + 1.5 * iqr
    outlier_count = int(((cleaned["unit_price"] < lower_bound) | (cleaned["unit_price"] > upper_bound)).sum())
    cleaned["unit_price"] = cleaned["unit_price"].clip(lower=lower_bound, upper=upper_bound)

    stats["iqr_bounds"] = (round(lower_bound, 2), round(upper_bound, 2))
    stats["outliers_capped"] = outlier_count
    return cleaned, stats

df_clean, clean_stats = clean_dataset(df_raw)

# Capture AFTER metrics
after_rows, after_cols = df_clean.shape
after_total_nulls = int(df_clean.isnull().sum().sum())
after_dups = int(df_clean.duplicated().sum())

print("=== AFTER CLEANING ===")
print(f"Shape: {after_rows} rows x {after_cols} cols | Total Nulls: {after_total_nulls} | Duplicates: {after_dups}")
print(f"IQR Bounds for unit_price: {clean_stats['iqr_bounds']} | Outliers Capped: {clean_stats['outliers_capped']}\n")
print(df_clean)

# Export cleaned_dataset.csv
df_clean.to_csv("cleaned_dataset.csv", index=False)

# Generate cleaning_log.md with Before/After Data Quality Comparison
log_md = f"""# Data Cleaning & Quality Log — Week 2 Day 4

## 1. Before vs. After Data Quality Comparison

| Quality Metric | Before Cleaning | After Cleaning | Action Taken |
| :--- | :---: | :---: | :--- |
| **Row Count** | {before_rows} | {after_rows} | Removed {before_dups} exact duplicate row (`Order ID 102`) |
| **Column Count** | {before_cols} | {after_cols} | Normalised headers to `snake_case` |
| **Total Missing Values** | {before_total_nulls} | {after_total_nulls} | Median, Mode, and Forward-Fill (`ffill`) imputation |
| **Duplicate Rows** | {before_dups} | {after_dups} | Applied `.drop_duplicates()` |
| **String Formatting** | Mixed case & whitespace | Standardised Title Case | Applied `.str.strip().str.title()` |
| **Date Column Type** | `object` (string) | `datetime64[ns]` | Converted `order_date` via `pd.to_datetime()` |
| **Price Outliers (`unit_price`)** | {clean_stats['outliers_capped']} (`$9,500.00`) | 0 (Capped at `${clean_stats['iqr_bounds'][1]:,.2f}`) | Capped using 1.5x IQR bounds `{clean_stats['iqr_bounds']}` |

## 2. Column-Level Imputation & Transformation Decisions
- **`units_sold` & `unit_price`:** Imputed missing values using **median** to prevent skew from extreme price outliers.
- **`customer_region` & `category`:** Standardised casing/whitespace first so identical categories merged properly, then imputed missing values using **mode**.
- **`daily_sensor_temp`:** Imputed sequential missing readings using **forward-fill (`ffill`)** appropriate for time-series continuity.
- **`unit_price` Outliers:** Detected values outside `[Q1 - 1.5*IQR, Q3 + 1.5*IQR]` (`{clean_stats['iqr_bounds']}`) and capped the `$9,500.00` anomaly to `${clean_stats['iqr_bounds'][1]:,.2f}`.
"""

with open("cleaning_log.md", "w", encoding="utf-8") as f:
    f.write(log_md)

print("\nSaved cleaned_dataset.csv and cleaning_log.md successfully!")