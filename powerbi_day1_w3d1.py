import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

plt.switch_backend("Agg")
print("=== STARTING WEEK 3 DAY 1: POWER BI STAR SCHEMA & 3-PAGE DASHBOARD ===\n")

# ==============================================================================
# 1. LOAD OR GENERATE CLEAN DATASET (clean_data.csv)
# ==============================================================================
rng = np.random.default_rng(301)
if os.path.exists("clean_data.csv"):
    df = pd.read_csv("clean_data.csv")
    df["order_date"] = pd.to_datetime(df["order_date"])
else:
    dates = pd.date_range("2026-01-01", "2026-12-31", freq="D")
    n = 400
    regions = ("North", "South", "East", "West")
    categories = ("Technology", "Furniture", "Office Supplies")
    products = {
        "Technology": ("Enterprise Laptop Pro", "Cloud Router X1", "4K Monitor Ultra"),
        "Furniture": ("Ergonomic Mesh Chair", "Standing Desk Pro", "Conference Table"),
        "Office Supplies": ("Laser Toner Pack", "A4 Paper Box", "Smart Whiteboard"),
    }
    chosen_cats = rng.choice(categories, size=n, p=(0.45, 0.30, 0.25))
    chosen_prods = [rng.choice(products[c]) for c in chosen_cats]
    qty = rng.integers(1, 15, size=n)
    price = np.round(rng.uniform(1500, 26000, size=n), 2)
    df = pd.DataFrame({
        "order_id": np.arange(7001, 7001 + n),
        "order_date": pd.to_datetime(rng.choice(dates, size=n)),
        "region": rng.choice(regions, size=n, p=(0.30, 0.28, 0.20, 0.22)),
        "category": chosen_cats,
        "product": chosen_prods,
        "quantity": qty,
        "unit_price": price,
        "revenue": np.round(qty * price, 2),
    })
    df.to_csv("clean_data.csv", index=False)

if "product" not in df.columns:
    df["product"] = df["category"] + " Item"
if "unit_price" not in df.columns:
    df["unit_price"] = np.round(df["revenue"] / df["quantity"].clip(lower=1), 2)

# ==============================================================================
# 2. BUILD STAR SCHEMA TABLES (FACT + DIMENSION TABLES FOR POWER BI)
# ==============================================================================
# Dimension 1: dim_date
dim_date = pd.DataFrame({"order_date": sorted(df["order_date"].unique())})
dim_date["date_key"] = dim_date["order_date"].dt.strftime("%Y%m%d").astype(int)
dim_date["year"] = dim_date["order_date"].dt.year
dim_date["quarter"] = "Q" + dim_date["order_date"].dt.quarter.astype(str)
dim_date["month_num"] = dim_date["order_date"].dt.month
dim_date["month_name"] = dim_date["order_date"].dt.strftime("%b")
dim_date["day_of_week"] = dim_date["order_date"].dt.strftime("%a")

# Dimension 2: dim_region
dim_region = pd.DataFrame({
    "region_id": ["REG-N","REG-S","REG-E","REG-W"],
    "region": ["North", "South", "East", "West"],
    "zone_lead": ["Aarav Sharma", "Priya Nair", "Rohan Das", "Meera Joshi"],
})

# Dimension 3: dim_product
unique_prods = df[["product", "category"]].drop_duplicates().sort_values(["category", "product"]).reset_index(drop=True)
unique_prods["product_id"] = ["PROD-" + f"{i+1:03d}" for i in range(len(unique_prods))]
dim_product = unique_prods[["product_id", "product", "category"]]

# Fact Table: fact_sales (linked via foreign keys)
fact_sales = (
    df.merge(dim_date[["order_date", "date_key"]], on="order_date", how="left")
      .merge(dim_region[["region", "region_id"]], on="region", how="left")
      .merge(dim_product[["product", "product_id"]], on="product", how="left")
)
fact_cols = ["order_id", "date_key", "order_date", "region_id", "region", "product_id", "category", "product", "quantity", "unit_price", "revenue"]
fact_sales = fact_sales[fact_cols].sort_values("order_id").reset_index(drop=True)

fact_sales.to_csv("fact_sales.csv", index=False)
dim_date.to_csv("dim_date.csv", index=False)
dim_region.to_csv("dim_region.csv", index=False)
dim_product.to_csv("dim_product.csv", index=False)

# ==============================================================================
# 3. RENDER 3-PAGE POWER BI REPORT & DATA MODEL DIAGRAM (PNG DELIVERABLE)
# ==============================================================================
total_rev = fact_sales["revenue"].sum()
total_orders = len(fact_sales)
aov = fact_sales["revenue"].mean()
top_region = fact_sales.groupby("region")["revenue"].sum().idxmax()

fig, axes = plt.subplots(2, 2, figsize=(14, 9))
ax_model = axes[0, 0]
ax_p1 = axes[0, 1]
ax_p2 = axes[1, 0]
ax_p3 = axes[1, 1]

# Panel A: Star Schema Data Model Verification
ax_model.axis("off")
ax_model.set_xlim(0, 10)
ax_model.set_ylim(0, 10)
ax_model.set_title("Data Model View — Star Schema (1:Many Relationships)", weight="bold", fontsize=11)

box_fact = dict(boxstyle="round,pad=0.5", facecolor="#1e3a8a", edgecolor="#0f172a", lw=1.5)
box_dim = dict(boxstyle="round,pad=0.45", facecolor="#e0f2fe", edgecolor="#0284c7", lw=1.3)

ax_model.text(5.0, 5.0, f"FACT_SALES\n({len(fact_sales)} rows)\nPK: order_id\nFK: date_key, region_id, product_id",
              ha="center", va="center", color="white", fontsize=9, weight="bold", bbox=box_fact)
ax_model.text(1.6, 8.2, f"DIM_DATE\n({len(dim_date)} rows)\nPK: date_key (1:*)\nYear, Quarter, Month",
              ha="center", va="center", color="#0f172a", fontsize=8.5, bbox=box_dim)
ax_model.text(8.4, 8.2, f"DIM_REGION\n({len(dim_region)} rows)\nPK: region_id (1:*)\nRegion, Zone Lead",
              ha="center", va="center", color="#0f172a", fontsize=8.5, bbox=box_dim)
ax_model.text(5.0, 1.3, f"DIM_PRODUCT\n({len(dim_product)} rows)\nPK: product_id (1:*)\nProduct, Category",
              ha="center", va="center", color="#0f172a", fontsize=8.5, bbox=box_dim)

ax_model.plot([2.5, 4.0], [7.3, 5.9], color="#0284c7", lw=2)
ax_model.plot([7.5, 6.0], [7.3, 5.9], color="#0284c7", lw=2)
ax_model.plot([5.0, 5.0], [2.4, 3.8], color="#0284c7", lw=2)

# Panel B: Report Page 1 — Executive Overview (Monthly Trend)
fact_sales["month_num"] = fact_sales["order_date"].dt.month
monthly_rev = fact_sales.groupby("month_num")["revenue"].sum() / 1e5
ax_p1.plot(monthly_rev.index, monthly_rev.values, marker="o", color="#2563eb", lw=2.2)
ax_p1.fill_between(monthly_rev.index, monthly_rev.values, color="#93c5fd", alpha=0.3)
ax_p1.set_title("Report Page 1: Overview — Monthly Revenue Trend (INR Lakhs)", weight="bold", fontsize=11)
ax_p1.set_xlabel("Month (1–12)")
ax_p1.set_ylabel("Revenue (INR Lakhs)")
ax_p1.grid(True, alpha=0.3)

# Panel C: Report Page 2 — Drill-Down (Region x Category)
piv_rc = fact_sales.pivot_table(values="revenue", index="region", columns="category", aggfunc="sum") / 1e5
piv_rc.plot(kind="bar", ax=ax_p2, colormap="viridis")
ax_p2.set_title("Report Page 2: Drill-Down — Region × Category Revenue (INR Lakhs)", weight="bold", fontsize=11)
ax_p2.set_ylabel("Revenue (INR Lakhs)")
ax_p2.tick_params(axis="x", rotation=0)

# Panel D: Report Page 3 — KPI Summary (Product Ranking)
prod_rev = fact_sales.groupby("product")["revenue"].sum().sort_values(ascending=True) / 1e5
ax_p3.barh(prod_rev.index, prod_rev.values, color="#0d9488")
ax_p3.set_title("Report Page 3: KPI Summary — Revenue by Product (INR Lakhs)", weight="bold", fontsize=11)
ax_p3.set_xlabel("Revenue (INR Lakhs)")

plt.suptitle(
    f"Power BI 3-Page Report & Star Schema (W3D1) | Total Rev: ₹{total_rev/1e5:.1f}L | Orders: {total_orders} | AOV: ₹{aov:,.0f} | Top Region: {top_region}",
    fontsize=12.5,
    weight="bold",
)
plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig("powerbi_w3d1_3page_dashboard.png", dpi=200)
plt.close()

# ==============================================================================
# 4. EXPORT DATA MODEL & POWER BI REPORT SPECIFICATION (MD)
# ==============================================================================
spec_md = f"""# Power BI Fundamentals & Star Schema Report Specification (Week 3 — Day 1)

## 1. Star Schema Data Model (`clean_data.csv` -> Fact & Dimensions)
- **Fact Table (`fact_sales.csv`):** `{len(fact_sales)}` rows (`order_id`, `date_key`, `region_id`, `product_id`, `quantity`, `unit_price`, `revenue`)
- **Date Dimension (`dim_date.csv`):** `{len(dim_date)}` unique dates (`date_key`, `order_date`, `year`, `quarter`, `month_num`, `month_name`, `day_of_week`) — **1:Many** on `date_key`
- **Region Dimension (`dim_region.csv`):** `{len(dim_region)}` regions (`region_id`, `region`, `zone_lead`) — **1:Many** on `region_id`
- **Product Dimension (`dim_product.csv`):** `{len(dim_product)}` products (`product_id`, `product`, `category`) — **1:Many** on `product_id`

## 2. Three Report Pages & Interactive Slicers
1. **Page 1 — Executive Overview:** KPI cards (`Total Revenue = ₹{total_rev:,.2f}`, `Orders = {total_orders}`, `AOV = ₹{aov:,.2f}`) + Monthly Revenue Trendline.
2. **Page 2 — Regional & Category Drill-Down:** Clustered Bar Chart (`Region × Category`) with hierarchical drill-down (`Region -> Category -> Product`).
3. **Page 3 — KPI Summary & Product Performance:** Ranked horizontal bar chart of top-performing products and summary matrix.
- **Global Synced Slicers:** `Date Range` (`dim_date[order_date]`), `Region` (`dim_region[region]`), and `Category` (`dim_product[category]`).

## 3. Power BI Desktop & Service Publish Checklist
- Import `fact_sales.csv`, `dim_date.csv`, `dim_region.csv`, and `dim_product.csv` into Power BI Desktop (`Get Data -> Text/CSV`).
- Verify `1:*` single-direction relationships in **Model View**, save as `powerbi_w3d1_sales_report.pbix`, and publish to **My Workspace** on Power BI Service (`Publish to web / View-only link`).
"""
with open("powerbi_data_model_spec.md", "w", encoding="utf-8") as f:
    f.write(spec_md)

print("\n=== ALL WEEK 3 DAY 1 DELIVERABLES GENERATED SUCCESSFULLY! ===")
print("1. fact_sales.csv, dim_date.csv, dim_region.csv, dim_product.csv")
print("2. powerbi_w3d1_3page_dashboard.png")
print("3. powerbi_data_model_spec.md")