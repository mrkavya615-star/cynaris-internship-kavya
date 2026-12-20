import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.tsa.seasonal import seasonal_decompose

plt.switch_backend("Agg")
print("=== STARTING PROJECT 1 — WEEK 2 (ALL 10 TASKS) ===\n")

# Build realistic Indian Superstore retail dataset (24 months, 240 orders)
rng = np.random.default_rng(42)
n_rows = 240
dates = pd.date_range("2025-01-01", "2026-12-20", periods=n_rows)
customers = [f"CUST-{i:03d}" for i in range(1, 61)]
regions = ("North", "South", "East", "West")
cat_map = {
    "Technology": ("Laptops", "Phones", "Accessories"),
    "Furniture": ("Chairs", "Tables", "Bookcases"),
    "Office Supplies": ("Binders", "Storage", "Paper"),
}
categories = tuple(cat_map.keys())

chosen_cats = rng.choice(categories, size=n_rows, p=(0.45, 0.30, 0.25))
chosen_subcats = [rng.choice(cat_map[c]) for c in chosen_cats]

raw_df = pd.DataFrame({
    "Order ID": np.arange(5001, 5001 + n_rows),
    "Order Date": dates.strftime("%Y-%m-%d"),
    "Customer ID": rng.choice(customers, size=n_rows),
    "Region": rng.choice(regions, size=n_rows, p=(0.30, 0.28, 0.20, 0.22)),
    "Category": chosen_cats,
    "Sub Category": chosen_subcats,
    "Quantity": rng.integers(1, 25, size=n_rows),
    "Unit Price": rng.choice((32000.0, 18000.0, 11500.0, 6500.0, 2400.0), size=n_rows),
})

season_boost = 1.0 + 0.18 * np.sin(2 * np.pi * dates.dayofyear / 365.25)
raw_df["Revenue"] = np.round(raw_df["Quantity"] * raw_df["Unit Price"] * season_boost, 2)

# Inject sample duplicates & nulls to test Day 4 cleaning & DQ validation
dirty_df = pd.concat([raw_df, raw_df.iloc[:4]], ignore_index=True)
dirty_df.loc[5, "Revenue"] = np.nan
dirty_df.loc[12, "Quantity"] = np.nan

# ==============================================================================
# DAY 4 (Tasks 7 & 8): DATA CLEANING PIPELINE + DATA QUALITY REPORT
# ==============================================================================
def run_data_quality_checks(df_in: pd.DataFrame) -> pd.DataFrame:
    checks = []
    null_total = int(df_in.isnull().sum().sum())
    checks.append({
        "check": "Null Values Check",
        "metric_value": null_total,
        "status": "PASS" if null_total == 0 else "FAIL"
    })

    dup_total = int(df_in.duplicated().sum())
    checks.append({
        "check": "Duplicate Rows Check",
        "metric_value": dup_total,
        "status": "PASS" if dup_total == 0 else "FAIL"
    })

    rev = df_in["Revenue"].dropna()
    outliers_3std = int((np.abs((rev - rev.mean()) / rev.std()) > 3).sum())
    checks.append({
        "check": "Revenue Outliers (>3 STD)",
        "metric_value": outliers_3std,
        "status": "PASS" if outliers_3std == 0 else "WARN"
    })

    numeric_ok = (
        pd.api.types.is_numeric_dtype(df_in["Revenue"])
        and pd.api.types.is_numeric_dtype(df_in["Quantity"])
    )
    checks.append({
        "check": "Numeric Schema Types",
        "metric_value": int(numeric_ok),
        "status": "PASS" if numeric_ok else "FAIL"
    })
    return pd.DataFrame(checks)

dq_before = run_data_quality_checks(dirty_df)
dq_before.to_csv("dq_report.csv", index=False)
print("[Day 4] Data Quality Report saved -> dq_report.csv")

def clean_dataset(df_in: pd.DataFrame) -> pd.DataFrame:
    dfc = df_in.copy()
    dfc.columns = [c.strip().lower().replace(" ", "_") for c in dfc.columns]
    dfc = dfc.drop_duplicates().reset_index(drop=True)
    for col in ("quantity", "unit_price", "revenue"):
        dfc[col] = dfc[col].fillna(dfc[col].median())
    dfc["order_date"] = pd.to_datetime(dfc["order_date"])
    dfc = dfc.sort_values("order_date").reset_index(drop=True)
    return dfc

df = clean_dataset(dirty_df)
df.to_csv("clean_data.csv", index=False)
print(f"[Day 4] Cleaned dataset saved -> clean_data.csv ({len(df)} clean rows)\n")

# ==============================================================================
# DAY 1 (Tasks 1 & 2): KPI VISUALISATIONS + HEATMAP, TREEMAP & BULLET CHART
# ==============================================================================
df["ym"] = df["order_date"].dt.to_period("M").astype(str)
monthly_rev = df.groupby("ym")["revenue"].sum()
region_rev = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
cat_rev = df.groupby("category")["revenue"].sum()

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
axes[0, 0].plot(monthly_rev.index, monthly_rev.values / 1e5, marker="o", color="#2563eb")
axes[0, 0].set_title("Monthly Revenue Trend (INR Lakhs)")
axes[0, 0].tick_params(axis="x", rotation=45)

axes[0, 1].bar(region_rev.index, region_rev.values / 1e5, color="#0d9488")
axes[0, 1].set_title("Revenue by Region (INR Lakhs)")

axes[1, 0].pie(cat_rev.values, labels=cat_rev.index, autopct="%1.1f%%", startangle=140)
axes[1, 0].set_title("Category Revenue Distribution")

top_sub = df.groupby("sub_category")["revenue"].sum().sort_values(ascending=True)
axes[1, 1].barh(top_sub.index, top_sub.values / 1e5, color="#6366f1")
axes[1, 1].set_title("Sub-Category Revenue (INR Lakhs)")
plt.tight_layout()
plt.savefig("w2_day1_kpi_charts.png", dpi=200)
plt.close()

# Chart 2A: Seaborn Heatmap (Region x Month)
piv_hm = df.pivot_table(index="region", columns="ym", values="revenue", aggfunc="sum", fill_value=0) / 1e5
plt.figure(figsize=(12, 4))
sns.heatmap(piv_hm, cmap="YlGnBu", annot=False)
plt.title("Heatmap: Region x Month Revenue (INR Lakhs)")
plt.tight_layout()
plt.savefig("w2_day1_heatmap.png", dpi=200)
plt.close()

# Chart 2B: Category x Subcategory Hierarchical Share Chart (Treemap-style)
sub_df = df.groupby(["category", "sub_category"], as_index=False)["revenue"].sum().sort_values("revenue", ascending=True)
plt.figure(figsize=(9, 5))
labels = sub_df["category"] + " — " + sub_df["sub_category"]
plt.barh(labels, sub_df["revenue"] / 1e5, color="#f59e0b")
plt.title("Category x Sub-Category Revenue Share (INR Lakhs)")
plt.xlabel("Revenue (INR Lakhs)")
plt.tight_layout()
plt.savefig("w2_day1_treemap.png", dpi=200)
plt.close()

# Chart 2C: Bullet Chart (Actual vs Target by Region)
targets = region_rev * 1.08
plt.figure(figsize=(8, 4))
y_pos = np.arange(len(region_rev))
plt.barh(y_pos, targets.values / 1e5, height=0.6, color="#e2e8f0", label="Target")
plt.barh(y_pos, region_rev.values / 1e5, height=0.32, color="#1d4ed8", label="Actual")
plt.yticks(y_pos, region_rev.index)
plt.xlabel("Revenue (INR Lakhs)")
plt.title("Bullet Chart: Actual vs. Target Revenue by Region")
plt.legend()
plt.tight_layout()
plt.savefig("w2_day1_bullet.png", dpi=200)
plt.close()
print("[Day 1] Saved w2_day1_kpi_charts.png, w2_day1_heatmap.png, w2_day1_treemap.png, w2_day1_bullet.png")

# ==============================================================================
# DAY 2 (Tasks 3 & 4): PIVOT TABLE, 7-DAY ROLLING AVG & SEASONAL DECOMPOSITION
# ==============================================================================
pivot_rc = df.pivot_table(index="region", columns="category", values="revenue", aggfunc="sum", margins=True)
pivot_rc.to_csv("w2_day2_pivot_table.csv")

df["rolling_7p_rev"] = df["revenue"].rolling(window=7, min_periods=1).mean()
monthly_ts = df.set_index("order_date")["revenue"].resample("ME").sum()
decomp = seasonal_decompose(monthly_ts, model="additive", period=12)
fig = decomp.plot()
fig.set_size_inches(10, 7)
plt.tight_layout()
plt.savefig("w2_day2_seasonal_decompose.png", dpi=200)
plt.close()
print("[Day 2] Saved w2_day2_pivot_table.csv & w2_day2_seasonal_decompose.png")

# ==============================================================================
# DAY 3 (Tasks 5 & 6): FULL EDA CORRELATION + COHORT RETENTION HEATMAP
# ==============================================================================
q1, q3 = df["revenue"].quantile((0.25, 0.75))
iqr = q3 - q1
iqr_outliers = df[(df["revenue"] < q1 - 1.5 * iqr) | (df["revenue"] > q3 + 1.5 * iqr)]

fig, axes = plt.subplots(1, 3, figsize=(14, 4))
axes[0].hist(df["revenue"] / 1e5, bins=15, color="#3b82f6", edgecolor="white")
axes[0].set_title("Revenue Distribution (INR Lakhs)")
sns.boxplot(data=df, x="region", y="revenue", ax=axes[1])
axes[1].set_title(f"Regional Boxplot (IQR Outliers: {len(iqr_outliers)})")
corr = df[["quantity", "unit_price", "revenue", "rolling_7p_rev"]].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", ax=axes[2])
axes[2].set_title("Numeric Correlation Matrix")
plt.tight_layout()
plt.savefig("w2_day3_eda_correlation.png", dpi=200)
plt.close()

# Cohort Retention Analysis + Customer Value Segments
df["order_month"] = df["order_date"].dt.to_period("M")
df["cohort_month"] = df.groupby("customer_id")["order_month"].transform("min")
df["cohort_index"] = (df["order_month"] - df["cohort_month"]).apply(lambda x: x.n)
cohort_counts = df.groupby(["cohort_month", "cohort_index"])["customer_id"].nunique().unstack(fill_value=0)
cohort_retention = cohort_counts.divide(cohort_counts.iloc[:, 0], axis=0).iloc[:8, :8]

plt.figure(figsize=(9, 5))
sns.heatmap(cohort_retention, annot=True, fmt=".0%", cmap="Blues")
plt.title("Customer Cohort Retention Heatmap (First 8 Cohorts)")
plt.tight_layout()
plt.savefig("w2_day3_cohort_heatmap.png", dpi=200)
plt.close()

cust_spend = df.groupby("customer_id", as_index=False)["revenue"].sum()
cust_spend["segment"] = pd.qcut(cust_spend["revenue"], q=3, labels=("Low", "Mid", "High"))
print("[Day 3] Saved w2_day3_eda_correlation.png & w2_day3_cohort_heatmap.png")

# ==============================================================================
# DAY 5 (Tasks 9 & 10): NUMPY MOVING AVERAGES, GROWTH RATES & BATCH KPI ARRAYS
# ==============================================================================
m_df = monthly_ts.reset_index().rename(columns={"order_date": "month", "revenue": "monthly_revenue"})
rev_arr = m_df["monthly_revenue"].to_numpy(dtype=float)

mom_growth = np.concatenate(((np.nan,), (np.diff(rev_arr) / rev_arr[:-1]) * 100))
ma_4 = np.concatenate((np.full(3, np.nan), np.convolve(rev_arr, np.ones(4) / 4, mode="valid")))
max_idx, min_idx = int(np.argmax(rev_arr)), int(np.argmin(rev_arr))

m_df["mom_growth_pct"] = np.round(mom_growth, 2)
m_df["moving_avg_4w"] = np.round(ma_4, 2)
m_df["peak_flag"] = np.where(
    m_df.index == max_idx, "MAX_MONTH",
    np.where(m_df.index == min_idx, "MIN_MONTH", "NORMAL")
)
m_df.to_csv("cleaned_dataset_with_numpy.csv", index=False)

baseline = rev_arr[0]
growth_index = rev_arr / baseline
norm_rev = (rev_arr - rev_arr.min()) / (rev_arr.max() - rev_arr.min())
pct_rank = np.array([np.mean(rev_arr <= v) * 100 for v in rev_arr])

df["regional_zscore"] = df.groupby("region")["revenue"].transform(
    lambda s: (s - s.mean()) / s.std(ddof=0)
)
batch_summary = pd.DataFrame({
    "month": m_df["month"].dt.strftime("%Y-%m"),
    "monthly_revenue": np.round(rev_arr, 2),
    "growth_index": np.round(growth_index, 3),
    "normalised_0_1": np.round(norm_rev, 3),
    "percentile_rank": np.round(pct_rank, 1),
})
batch_summary.to_csv("w2_day5_numpy_kpi_summary.csv", index=False)

print("[Day 5] Saved cleaned_dataset_with_numpy.csv & w2_day5_numpy_kpi_summary.csv")
print("\n=== ALL 10 WEEK 2 PROJECT TASKS COMPLETE! ===")