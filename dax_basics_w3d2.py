import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

plt.switch_backend("Agg")
print("=== STARTING WEEK 3 DAY 2: DAX BASICS & KPI SCORECARDS ===\n")

# ==============================================================================
# 1. GENERATE 2-YEAR SALES DATASET (2025–2026) FOR DAX TIME INTELLIGENCE
# ==============================================================================
rng = np.random.default_rng(302)
dates = pd.date_range("2025-01-01", "2026-12-31", freq="D")
n = 500

regions = ("North", "South", "East", "West")
categories = ("Technology", "Furniture", "Office Supplies")
products = {
    "Technology": ("Enterprise Laptop Pro", "Cloud Router X1", "4K Monitor Ultra"),
    "Furniture": ("Ergonomic Mesh Chair", "Standing Desk Pro", "Conference Table"),
    "Office Supplies": ("Laser Toner Pack", "A4 Paper Box", "Smart Whiteboard"),
}

chosen_dates = pd.to_datetime(rng.choice(dates, size=n))
chosen_regions = rng.choice(regions, size=n, p=(0.30, 0.28, 0.20, 0.22))
chosen_cats = rng.choice(categories, size=n, p=(0.45, 0.30, 0.25))
chosen_prods = [rng.choice(products[c]) for c in chosen_cats]
qty = rng.integers(1, 15, size=n)
unit_price = np.round(rng.uniform(1500, 26000, size=n), 2)

# Apply 15% YoY growth in 2026 and realistic cost ratios
yoy_mult = np.where(chosen_dates.year == 2026, 1.15, 1.0)
revenue = np.round(qty * unit_price * yoy_mult, 2)
cost = np.round(revenue * rng.uniform(0.58, 0.78, size=n), 2)

sales = pd.DataFrame({
    "order_id": np.arange(8001, 8001 + n),
    "order_date": chosen_dates,
    "region": chosen_regions,
    "category": chosen_cats,
    "product": chosen_prods,
    "quantity": qty,
    "unit_price": unit_price,
    "revenue": revenue,
    "cost": cost,
}).sort_values(["order_date", "order_id"]).reset_index(drop=True)

# Calculated Column Equivalent: Profit Margin % (row-by-row)
sales["profit_margin_pct"] = np.round(((sales["revenue"] - sales["cost"]) / sales["revenue"]) * 100.0, 2)

# Running Total Equivalent (EARLIER / cumulative sum ordered by order_date, order_id)
sales["running_total_revenue"] = sales["revenue"].cumsum().round(2)
sales.to_csv("sales_dax_w3d2.csv", index=False)

# ==============================================================================
# 2. COMPUTE ALL DAX MEASURES & PROJECT TASK KPIs IN PYTHON
# ==============================================================================
sales["year"] = sales["order_date"].dt.year
sales["month"] = sales["order_date"].dt.month

total_revenue = float(sales["revenue"].sum())
cy_rev = float(sales.loc[sales["year"] == 2026, "revenue"].sum())
py_rev = float(sales.loc[sales["year"] == 2025, "revenue"].sum())
yoy_growth_pct = ((cy_rev - py_rev) / py_rev) * 100.0

# MoM Growth (Dec 2026 vs Nov 2026)
dec_2026_rev = float(sales.loc[(sales["year"] == 2026) & (sales["month"] == 12), "revenue"].sum())
nov_2026_rev = float(sales.loc[(sales["year"] == 2026) & (sales["month"] == 11), "revenue"].sum())
mom_growth_pct = ((dec_2026_rev - nov_2026_rev) / nov_2026_rev) * 100.0

# Filtered Measure using CALCULATE (e.g., Technology Revenue)
tech_revenue = float(sales.loc[sales["category"] == "Technology", "revenue"].sum())

# Top Product using TOPN(1, ...)
prod_totals = sales.groupby("product")["revenue"].sum().sort_values(ascending=False)
top_product = str(prod_totals.index[0])
top_product_rev = float(prod_totals.iloc[0])

# Average Order Value (AOV) & Average Profit Margin %
aov = float(sales["revenue"].mean())
avg_margin_pct = float(sales["profit_margin_pct"].mean())

kpi_summary = pd.DataFrame({
    "DAX_Measure": [
        "Total Revenue",
        "2026 YTD Revenue (DATESYTD)",
        "2025 Prior Year Revenue",
        "YoY Growth %",
        "Dec 2026 MoM Growth %",
        "Technology Revenue (CALCULATE)",
        "Top Product (TOPN)",
        "Average Order Value (AOV)",
        "Avg Profit Margin %",
    ],
    "Computed_Value": [
        f"₹{total_revenue:,.2f}",
        f"₹{cy_rev:,.2f}",
        f"₹{py_rev:,.2f}",
        f"{yoy_growth_pct:.2f}%",
        f"{mom_growth_pct:.2f}%",
        f"₹{tech_revenue:,.2f}",
        f"{top_product} (₹{top_product_rev:,.2f})",
        f"₹{aov:,.2f}",
        f"{avg_margin_pct:.2f}%",
    ],
})
kpi_summary.to_csv("dax_kpi_summary_w3d2.csv", index=False)

# ==============================================================================
# 3. WRITE DELIVERABLE: dax_measures.md (ALL PRACTICAL & PROJECT DAX FORMULAS)
# ==============================================================================
dax_md = f"""# DAX Basics & KPI Scorecards — Week 3 Day 2 (`dax_measures.md`)

## Part A: 5 Core DAX Expressions & Explanations (Practical Tasks)

### 1. Filtered Measure using `CALCULATE()`
```dax
Technology Revenue =
CALCULATE(
    SUM(Sales[Revenue]),
    Sales[Category] = "Technology"
)
```
- **Explanation:** `CALCULATE()` modifies the active filter context so `SUM(Sales[Revenue])` evaluates strictly for rows where `Sales[Category] = "Technology"` (**Observed Value:** `₹{tech_revenue:,.2f}`).

### 2. Year-to-Date (YTD) Sales Measure using `DATESYTD()`
```dax
YTD Sales =
CALCULATE(
    SUM(Sales[Revenue]),
    DATESYTD(DimDate[OrderDate])
)
```
- **Explanation:** `DATESYTD()` returns a single-column table of dates from January 1 of the current filter year up to the latest date in the filter context (**Observed 2026 YTD:** `₹{cy_rev:,.2f}`).

### 3. Running Total Measure using `EARLIER()`
```dax
Running Total Revenue =
CALCULATE(
    SUM(Sales[Revenue]),
    FILTER(
        ALL(Sales),
        Sales[OrderDate] <= EARLIER(Sales[OrderDate])
    )
)
```
- **Explanation:** `EARLIER()` accesses the outer row context's `OrderDate` inside a nested row scan (`FILTER(ALL(Sales), ...)`), summing all orders up to and including the current row's date (**Final Cumulative Total:** `₹{total_revenue:,.2f}`).

### 4. Calculated Column for `Profit Margin %`
```dax
Profit Margin % =
DIVIDE(
    Sales[Revenue] - Sales[Cost],
    Sales[Revenue],
    0
) * 100
```
- **Explanation:** Evaluated row-by-row at data refresh time using row context and stored in the model (**Average Order Margin:** `{avg_margin_pct:.2f}%`).

### 5. Context Transition: Row Context vs. Filter Context
- **Row Context:** Exists automatically inside calculated columns and iterator functions (`SUMX`, `FILTER`, `AVERAGEX`). It knows *which single row* is currently being evaluated, but does **not** filter related tables on its own.
- **Filter Context:** Created by report visuals, slicers, page filters, and `CALCULATE()` filter arguments. It restricts the set of rows visible before an aggregation runs.
- **Context Transition:** Wrapping an expression in `CALCULATE()` inside a row context converts every column value of the current row into an equivalent filter context—allowing measures to evaluate per row dynamically.

---

## Part B: Today's Project Task — KPI Scorecard DAX Measures

```dax
Total Revenue = SUM(Sales[Revenue])

CY Revenue = TOTALYTD([Total Revenue], DimDate[OrderDate])
PY Revenue = CALCULATE([Total Revenue], SAMEPERIODLASTYEAR(DimDate[OrderDate]))
YoY Growth % = DIVIDE([CY Revenue] - [PY Revenue], [PY Revenue], 0)

Prev Month Revenue = CALCULATE([Total Revenue], DATEADD(DimDate[OrderDate], -1, MONTH))
MoM Growth % = DIVIDE([Total Revenue] - [Prev Month Revenue], [Prev Month Revenue], 0)

Top Product =
CALCULATE(
    SELECTEDVALUE(Sales[Product]),
    TOPN(1, VALUES(Sales[Product]), [Total Revenue], DESC)
)

Avg Order Value = AVERAGE(Sales[Revenue])
```

| KPI Measure | Computed Result (2025–2026 Dataset) |
| :--- | :--- |
| **Total Revenue** | `₹{total_revenue:,.2f}` |
| **YoY Growth % (2026 vs 2025)** | `{yoy_growth_pct:.2f}%` |
| **MoM Growth % (Dec vs Nov 2026)** | `{mom_growth_pct:.2f}%` |
| **Top Product (`TOPN`)** | `{top_product}` (`₹{top_product_rev:,.2f}`) |
| **Average Order Value (AOV)** | `₹{aov:,.2f}` |
"""
with open("dax_measures.md", "w", encoding="utf-8") as f:
    f.write(dax_md)

# ==============================================================================
# 4. RENDER KPI SCORECARD VISUAL PAGE (dax_kpi_scorecard_w3d2.png)
# ==============================================================================
fig = plt.figure(figsize=(14, 8))
gs = fig.add_gridspec(2, 4, height_ratios=[1, 2.2], hspace=0.35, wspace=0.25)

cards = [
    ("TOTAL REVENUE", f"₹{total_revenue/1e5:.2f} L", "2025–2026 Cumulative", "#1e3a8a"),
    ("YoY GROWTH %", f"+{yoy_growth_pct:.1f}%", f"2026 vs 2025 SPLY", "#0d9488"),
    ("AVG ORDER VALUE", f"₹{aov:,.0f}", f"Avg Margin: {avg_margin_pct:.1f}%", "#2563eb"),
    ("TOP PRODUCT (TOPN)", top_product, f"₹{top_product_rev/1e5:.2f} L Sales", "#d97706"),
]

for idx, (title, val, sub, color) in enumerate(cards):
    ax_c = fig.add_subplot(gs[0, idx])
    ax_c.axis("off")
    ax_c.add_patch(plt.Rectangle((0, 0), 1, 1, facecolor="#f8fafc", edgecolor=color, lw=2.5, transform=ax_c.transAxes))
    ax_c.text(0.5, 0.78, title, ha="center", va="center", fontsize=9.5, weight="bold", color="#475569", transform=ax_c.transAxes)
    ax_c.text(0.5, 0.45, val, ha="center", va="center", fontsize=14 if idx < 3 else 11.5, weight="bold", color=color, transform=ax_c.transAxes)
    ax_c.text(0.5, 0.16, sub, ha="center", va="center", fontsize=8.5, color="#64748b", transform=ax_c.transAxes)

ax_left = fig.add_subplot(gs[1, :2])
yr_cat = sales.pivot_table(values="revenue", index="category", columns="year", aggfunc="sum") / 1e5
yr_cat.plot(kind="bar", ax=ax_left, color=["#94a3b8", "#2563eb"])
ax_left.set_title("YoY Revenue Comparison by Category (2025 vs 2026, INR Lakhs)", weight="bold")
ax_left.set_ylabel("Revenue (INR Lakhs)")
ax_left.tick_params(axis="x", rotation=0)

ax_right = fig.add_subplot(gs[1, 2:])
top5 = prod_totals.head(5).sort_values(ascending=True) / 1e5
ax_right.barh(top5.index, top5.values, color="#0d9488")
ax_right.set_title("Top 5 Products Ranking via TOPN DAX Logic (INR Lakhs)", weight="bold")
ax_right.set_xlabel("Revenue (INR Lakhs)")

fig.suptitle("Power BI KPI Scorecard Report Page — Week 3 Day 2: DAX Basics", fontsize=13.5, weight="bold")
plt.savefig("dax_kpi_scorecard_w3d2.png", dpi=200, bbox_inches="tight")
plt.close()

print("\n=== ALL WEEK 3 DAY 2 DELIVERABLES GENERATED SUCCESSFULLY! ===")