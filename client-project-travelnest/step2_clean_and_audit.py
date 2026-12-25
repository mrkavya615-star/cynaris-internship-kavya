import pandas as pd
import numpy as np

orders_raw = pd.read_csv("client-project-travelnest/da_b2b_orders.csv")
cat_raw = pd.read_csv("client-project-travelnest/da_product_catalogue.csv")
cust_raw = pd.read_csv("client-project-travelnest/da_customer_profiles.csv")

def summarize_df(df, name):
    lines = [
        f"### {name}",
        f"- **Rows:** {len(df)} | **Columns:** {df.shape[1]}",
        f"- **Exact Duplicate Rows:** {df.duplicated().sum()}",
        f"- **Total Null Cells:** {int(df.isnull().sum().sum())}",
        "",
        "| Column | Dtype | Non-Null | Nulls | Null Rate (%) | Unique |",
        "|---|---|---:|---:|---:|---:|"
    ]
    for col in df.columns:
        nulls = int(df[col].isnull().sum())
        rate = round(df[col].isnull().mean() * 100, 2)
        lines.append(f"| `{col}` | `{df[col].dtype}` | {df[col].notnull().sum()} | {nulls} | {rate}% | {df[col].nunique()} |")
    lines.append("")
    return "\n".join(lines)

report_sections = [
    "# TravelNest OTA — Milestone 1: Data Audit & Cleaning Report\n",
    "## 1. Raw Dataset Audit (Before Cleaning)\n",
    summarize_df(orders_raw, "da_b2b_orders.csv (Raw)"),
    summarize_df(cat_raw, "da_product_catalogue.csv (Raw)"),
    summarize_df(cust_raw, "da_customer_profiles.csv (Raw)")
]

anomalies = []

cust = cust_raw.copy()
cust.columns = cust.columns.str.strip().str.lower()
for col in cust.select_dtypes(include="object").columns:
    cust[col] = cust[col].astype(str).str.strip().replace({"nan": np.nan, "None": np.nan, "": np.nan})

dup_cust = int(cust.duplicated().sum())
if dup_cust:
    anomalies.append(f"- **Customer Profiles:** Removed {dup_cust} exact duplicate rows.")
cust = cust.drop_duplicates()

id_col_cust = cust.columns[0]
dup_cust_id = int(cust.duplicated(subset=[id_col_cust]).sum())
if dup_cust_id:
    anomalies.append(f"- **Customer Profiles:** Deduplicated {dup_cust_id} duplicate `{id_col_cust}` entries (kept first).")
cust = cust.drop_duplicates(subset=[id_col_cust], keep="first")

for col in cust.columns:
    if "date" in col:
        cust[col] = pd.to_datetime(cust[col], errors="coerce")
        bad_dates = int(cust[col].isnull().sum())
        if bad_dates:
            anomalies.append(f"- **Customer Profiles (`{col}`):** Found {bad_dates} missing/unparseable dates.")
    elif cust[col].isnull().sum() > 0:
        null_cnt = int(cust[col].isnull().sum())
        if pd.api.types.is_numeric_dtype(cust[col]):
            med = cust[col].median()
            cust[col] = cust[col].fillna(med)
            anomalies.append(f"- **Customer Profiles (`{col}`):** Imputed {null_cnt} nulls with median (`{med}`).")
        else:
            mode_val = cust[col].mode()[0] if not cust[col].mode().empty else "Unknown"
            cust[col] = cust[col].fillna(mode_val)
            anomalies.append(f"- **Customer Profiles (`{col}`):** Imputed {null_cnt} nulls with mode (`{mode_val}`).")

cat = cat_raw.copy()
cat.columns = cat.columns.str.strip().str.lower()
for col in cat.select_dtypes(include="object").columns:
    cat[col] = cat[col].astype(str).str.strip().replace({"nan": np.nan, "None": np.nan, "": np.nan})

dup_cat = int(cat.duplicated().sum())
if dup_cat:
    anomalies.append(f"- **Product Catalogue:** Removed {dup_cat} exact duplicate rows.")
cat = cat.drop_duplicates()

id_col_cat = cat.columns[0]
dup_cat_id = int(cat.duplicated(subset=[id_col_cat]).sum())
if dup_cat_id:
    anomalies.append(f"- **Product Catalogue:** Deduplicated {dup_cat_id} duplicate `{id_col_cat}` entries.")
cat = cat.drop_duplicates(subset=[id_col_cat], keep="first")

for col in cat.columns:
    if cat[col].isnull().sum() > 0:
        null_cnt = int(cat[col].isnull().sum())
        if pd.api.types.is_numeric_dtype(cat[col]):
            med = cat[col].median()
            cat[col] = cat[col].fillna(med)
            anomalies.append(f"- **Product Catalogue (`{col}`):** Imputed {null_cnt} nulls with median (`{med}`).")
        else:
            mode_val = cat[col].mode()[0] if not cat[col].mode().empty else "Unknown"
            cat[col] = cat[col].fillna(mode_val)
            anomalies.append(f"- **Product Catalogue (`{col}`):** Imputed {null_cnt} nulls with mode (`{mode_val}`).")
    if pd.api.types.is_numeric_dtype(cat[col]) and any(k in col for k in ["price", "cost", "rate", "margin"]):
        neg_cnt = int((cat[col] <= 0).sum())
        if neg_cnt:
            med = cat.loc[cat[col] > 0, col].median()
            cat.loc[cat[col] <= 0, col] = med
            anomalies.append(f"- **Product Catalogue (`{col}`):** Fixed {neg_cnt} non-positive values (`<= 0`) using positive median (`{med}`).")

orders = orders_raw.copy()
orders.columns = orders.columns.str.strip().str.lower()
for col in orders.select_dtypes(include="object").columns:
    orders[col] = orders[col].astype(str).str.strip().replace({"nan": np.nan, "None": np.nan, "": np.nan})

dup_ord = int(orders.duplicated().sum())
if dup_ord:
    anomalies.append(f"- **B2B Orders:** Removed {dup_ord} exact duplicate rows.")
orders = orders.drop_duplicates()

id_col_ord = orders.columns[0]
dup_ord_id = int(orders.duplicated(subset=[id_col_ord]).sum())
if dup_ord_id:
    anomalies.append(f"- **B2B Orders:** Deduplicated {dup_ord_id} duplicate `{id_col_ord}` entries.")
orders = orders.drop_duplicates(subset=[id_col_ord], keep="first")

for col in orders.columns:
    if "date" in col:
        orders[col] = pd.to_datetime(orders[col], errors="coerce")
        bad_dates = int(orders[col].isnull().sum())
        if bad_dates:
            orders = orders.dropna(subset=[col])
            anomalies.append(f"- **B2B Orders (`{col}`):** Dropped {bad_dates} rows with missing/invalid dates.")
    elif orders[col].isnull().sum() > 0:
        null_cnt = int(orders[col].isnull().sum())
        if pd.api.types.is_numeric_dtype(orders[col]):
            med = orders[col].median()
            orders[col] = orders[col].fillna(med)
            anomalies.append(f"- **B2B Orders (`{col}`):** Imputed {null_cnt} nulls with median (`{med}`).")
        else:
            mode_val = orders[col].mode()[0] if not orders[col].mode().empty else "Unknown"
            orders[col] = orders[col].fillna(mode_val)
            anomalies.append(f"- **B2B Orders (`{col}`):** Imputed {null_cnt} nulls with mode (`{mode_val}`).")
    if pd.api.types.is_numeric_dtype(orders[col]) and "return" in col:
        neg_cnt = int((orders[col] < 0).sum())
        if neg_cnt:
            orders.loc[orders[col] < 0, col] = 0
            anomalies.append(f"- **B2B Orders (`{col}`):** Fixed {neg_cnt} negative return quantities (`< 0`) to `0`.")
    elif pd.api.types.is_numeric_dtype(orders[col]) and any(k in col for k in ["amount", "price", "revenue", "qty", "quantity", "total"]):
        neg_cnt = int((orders[col] <= 0).sum())
        if neg_cnt:
            med = orders.loc[orders[col] > 0, col].median()
            orders.loc[orders[col] <= 0, col] = med
            anomalies.append(f"- **B2B Orders (`{col}`):** Replaced {neg_cnt} non-positive values (`<= 0`) with positive median (`{med}`).")
orders.to_csv("client-project-travelnest/clean_b2b_orders.csv", index=False)
cat.to_csv("client-project-travelnest/clean_product_catalogue.csv", index=False)
cust.to_csv("client-project-travelnest/clean_customer_profiles.csv", index=False)

if not anomalies:
    anomalies.append("- Standardized column names, trimmed string whitespace, parsed all date columns to `datetime64[ns]`, and verified zero nulls or duplicates across all 3 tables.")

report_sections.append("## 2. Anomalies Detected & Cleaning Actions Applied\n")
report_sections.append("\n".join(anomalies) + "\n")
report_sections.append("## 3. Clean Dataset Summary (After Cleaning)\n")
report_sections.append(summarize_df(orders, "clean_b2b_orders.csv (Cleaned)"))
report_sections.append(summarize_df(cat, "clean_product_catalogue.csv (Cleaned)"))
report_sections.append(summarize_df(cust, "clean_customer_profiles.csv (Cleaned)"))

report_text = "\n".join(report_sections)
with open("client-project-travelnest/DATA_QUALITY_REPORT.md", "w", encoding="utf-8") as f:
    f.write(report_text)

print("CLEANING COMPLETE! Generated DATA_QUALITY_REPORT.md and 3 clean CSV files.\n")
print("\n".join(anomalies))