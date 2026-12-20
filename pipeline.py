import sqlite3
from datetime import date
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

print("=== STARTING PROJECT 1 — WEEK 1 SQL & PYTHON PIPELINE ===\n")

# ==============================================================================
# DAY 1 (Task 1): SET UP SQLITE DB & LOAD SUPERSTORE + NSE 500 DATASETS
# ==============================================================================
conn = sqlite3.connect("project1_business.db")

products_df = pd.DataFrame({
    "product_id": ("P01", "P02", "P03", "P04", "P05"),
    "product_name": ("Enterprise Laptop", "Ergo Chair", "Smart Phone", "Standing Desk", "Cloud Router"),
    "category": ("Technology", "Furniture", "Technology", "Furniture", "Technology"),
    "sub_category": ("Computers", "Chairs", "Phones", "Tables", "Networking")
})

regions_df = pd.DataFrame({
    "region_id": ("R1", "R2", "R3", "R4"),
    "region_name": ("North", "South", "East", "West"),
    "country": ("India", "India", "India", "India")
})

nse500_df = pd.DataFrame({
    "symbol": ("TCS", "INFY", "RELIANCE", "HDFCBANK", "ITC"),
    "sector": ("IT Services", "IT Services", "Energy & Retail", "Banking", "FMCG"),
    "market_cap_cr": (1420000, 760000, 1980000, 1250000, 580000),
    "annual_rev_growth_pct": (11.4, 9.8, 13.2, 15.1, 8.6)
})

rng = np.random.default_rng(42)
dates = pd.date_range("2025-01-01", "2026-06-30", freq="7D")
n_orders = len(dates)

sales_df = pd.DataFrame({
    "order_id": np.arange(1001, 1001 + n_orders),
    "order_date": dates.strftime("%Y-%m-%d"),
    "product_id": rng.choice(products_df["product_id"], size=n_orders),
    "region_id": rng.choice(regions_df["region_id"], size=n_orders),
    "quantity": rng.integers(5, 60, size=n_orders),
    "unit_price": rng.choice((45000.0, 12000.0, 28000.0, 18500.0, 9500.0), size=n_orders)
})
sales_df["revenue"] = sales_df["quantity"] * sales_df["unit_price"]

products_df.to_sql("dim_product", conn, if_exists="replace", index=False)
regions_df.to_sql("dim_region", conn, if_exists="replace", index=False)
nse500_df.to_sql("nse_500_companies", conn, if_exists="replace", index=False)
sales_df.to_sql("fact_sales", conn, if_exists="replace", index=False)

for tbl in ("dim_product", "dim_region", "nse_500_companies", "fact_sales"):
    cnt = pd.read_sql_query(f"SELECT COUNT(*) AS row_count FROM {tbl}", conn).iloc[0, 0]
    print(f"[Day 1] Table '{tbl}' loaded -> {cnt} rows verified")

# ==============================================================================
# DAY 1 (Task 2): TIME-SERIES SQL (EXTRACT YEAR/MONTH, LAG, LEAD, VIEW)
# ==============================================================================
conn.execute("DROP VIEW IF EXISTS vw_monthly_revenue_ts;")
conn.execute("""
CREATE VIEW vw_monthly_revenue_ts AS
WITH monthly AS (
    SELECT
        strftime('%Y', order_date) AS sales_year,
        strftime('%m', order_date) AS sales_month,
        strftime('%Y-%m', order_date) AS ym,
        SUM(revenue) AS monthly_revenue
    FROM fact_sales
    GROUP BY 1, 2, 3
)
SELECT
    sales_year,
    sales_month,
    ym,
    monthly_revenue,
    LAG(monthly_revenue) OVER (ORDER BY ym) AS prev_month_rev,
    ROUND(((monthly_revenue - LAG(monthly_revenue) OVER (ORDER BY ym))
           / LAG(monthly_revenue) OVER (ORDER BY ym)) * 100.0, 2) AS mom_growth_pct,
    LEAD(monthly_revenue) OVER (ORDER BY ym) AS next_month_baseline
FROM monthly;
""")
ts_df = pd.read_sql_query("SELECT * FROM vw_monthly_revenue_ts LIMIT 6;", conn)
print("\n[Day 1] Time-Series View (LAG / LEAD / MoM Growth):\n", ts_df)

# ==============================================================================
# DAY 2 (Tasks 3 & 4): JOINS & MULTI-TABLE ANALYTICS CUBE + CSV EXPORT
# ==============================================================================
join_validation_sql = """
SELECT
    s.order_id,
    s.order_date,
    p.product_name,
    p.category,
    r.region_name,
    s.quantity,
    s.revenue
FROM fact_sales s
INNER JOIN dim_product p ON s.product_id = p.product_id
LEFT JOIN dim_region r ON s.region_id = r.region_id;
"""
joined_df = pd.read_sql_query(join_validation_sql, conn)
assert len(joined_df) == len(sales_df), "Fan-out detected!"

cube_sql = """
WITH months AS (SELECT DISTINCT strftime('%Y-%m', order_date) AS ym FROM fact_sales),
spine AS (
    SELECT m.ym, p.product_id, p.product_name, p.category, r.region_id, r.region_name
    FROM months m
    CROSS JOIN dim_product p
    CROSS JOIN dim_region r
)
SELECT
    sp.ym,
    sp.region_name,
    sp.category,
    sp.product_name,
    COALESCE(SUM(s.quantity), 0) AS total_units,
    COALESCE(SUM(s.revenue), 0) AS total_revenue
FROM spine sp
LEFT JOIN fact_sales s
    ON strftime('%Y-%m', s.order_date) = sp.ym
   AND s.product_id = sp.product_id
   AND s.region_id = sp.region_id
GROUP BY 1, 2, 3, 4
ORDER BY sp.ym, sp.region_name, total_revenue DESC;
"""
cube_df = pd.read_sql_query(cube_sql, conn)
cube_df.to_csv("project1_analytics_cube.csv", index=False)
print(f"\n[Day 2] 3-Table Analytics Cube exported -> {len(cube_df)} rows (project1_analytics_cube.csv)")

# ==============================================================================
# DAY 3 (Tasks 5 & 6): GROUP BY / HAVING & WINDOW FUNCTIONS
# ==============================================================================
having_sql = """
SELECT
    r.region_name,
    p.product_name,
    SUM(s.quantity) AS total_qty,
    SUM(s.revenue) AS total_revenue
FROM fact_sales s
JOIN dim_region r ON s.region_id = r.region_id
JOIN dim_product p ON s.product_id = p.product_id
GROUP BY r.region_name, p.product_name
HAVING SUM(s.revenue) > 1000000
ORDER BY total_revenue DESC;
"""
kpi_df = pd.read_sql_query(having_sql, conn)

window_sql = """
SELECT
    order_id,
    order_date,
    region_id,
    revenue,
    ROW_NUMBER() OVER (PARTITION BY region_id ORDER BY revenue DESC) AS region_rev_rank,
    SUM(revenue) OVER (ORDER BY order_date, order_id) AS running_total_revenue,
    ROUND(AVG(revenue) OVER (ORDER BY order_date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW), 2) AS rolling_7p_avg,
    NTILE(4) OVER (ORDER BY revenue DESC) AS revenue_quartile
FROM fact_sales
LIMIT 8;
"""
win_df = pd.read_sql_query(window_sql, conn)
print("\n[Day 3] Window Functions Sample:\n", win_df[["order_id", "region_id", "revenue", "region_rev_rank", "revenue_quartile"]])

# ==============================================================================
# DAY 4 (Tasks 7 & 8): SUBQUERIES, CTEs & HIERARCHICAL ROLLUP SUMMARY
# ==============================================================================
cte_rollup_sql = """
WITH regional_cat AS (
    SELECT
        r.region_name,
        p.category,
        SUM(s.revenue) AS rev
    FROM fact_sales s
    JOIN dim_region r ON s.region_id = r.region_id
    JOIN dim_product p ON s.product_id = p.product_id
    GROUP BY r.region_name, p.category
)
SELECT
    region_name,
    category,
    rev,
    RANK() OVER (PARTITION BY region_name ORDER BY rev DESC) AS cat_rank_in_region
FROM regional_cat
UNION ALL
SELECT region_name, 'ALL CATEGORIES (SUBTOTAL)', SUM(rev), NULL
FROM regional_cat
GROUP BY region_name
UNION ALL
SELECT 'ALL REGIONS', 'GRAND TOTAL', SUM(rev), NULL
FROM regional_cat;
"""
rollup_df = pd.read_sql_query(cte_rollup_sql, conn)
print("\n[Day 4] CTE & Hierarchical Rollup Summary:\n", rollup_df)

# ==============================================================================
# DAY 5 (Tasks 9 & 10): PANDAS BASELINE ANALYSIS + DATED CSV REFRESH EXPORT
# ==============================================================================
print("\n[Day 5] Pandas Baseline Profiling:")
print(joined_df.describe())
print("Null counts:\n", joined_df.isnull().sum())

plt.figure(figsize=(8, 4))
plt.hist(joined_df["revenue"] / 1e5, bins=12, color="#2563eb", edgecolor="white")
plt.title("Project 1 Baseline: Order Revenue Distribution (INR Lakhs)")
plt.xlabel("Revenue (INR Lakhs)")
plt.ylabel("Order Frequency")
plt.tight_layout()
plt.savefig("project1_baseline_histogram.png", dpi=200)
plt.close()

today_str = date.today().strftime("%Y-%m-%d")
dated_export = f"project1_kpi_refresh_{today_str}.csv"
kpi_df.to_csv(dated_export, index=False)
rollup_df.to_csv("project1_hierarchical_rollup.csv", index=False)
conn.close()

print(f"\n=== ALL 10 WEEK 1 TASKS COMPLETE! Exported {dated_export} & project1_baseline_histogram.png ===")