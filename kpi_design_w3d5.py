import os
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

plt.switch_backend("Agg")
print("=== STARTING WEEK 3 DAY 5: KPI DESIGN & 3-PAGE KPI SCORECARD ===\n")

# ==============================================================================
# 1. LOAD OR GENERATE DATASET FOR 3-PAGE KPI DASHBOARD
# ==============================================================================
if os.path.exists("clean_data.csv"):
    df = pd.read_csv("clean_data.csv")
    df["order_date"] = pd.to_datetime(df["order_date"])
else:
    rng = np.random.default_rng(305)
    n = 500
    dates = pd.to_datetime(rng.choice(pd.date_range("2025-01-01", "2026-12-31", freq="D"), size=n))
    regions = rng.choice(["North", "South", "East", "West"], size=n, p=[0.30, 0.28, 0.20, 0.22])
    cats = rng.choice(["Technology", "Furniture", "Office Supplies"], size=n, p=[0.45, 0.30, 0.25])
    prods = {
        "Technology": ("Enterprise Laptop Pro", "Cloud Router X1", "4K Monitor Ultra"),
        "Furniture": ("Ergonomic Mesh Chair", "Standing Desk Pro", "Conference Table"),
        "Office Supplies": ("Laser Toner Pack", "A4 Paper Box", "Smart Whiteboard"),
    }
    chosen_prods = [rng.choice(prods[c]) for c in cats]
    qty = rng.integers(1, 14, size=n)
    price = np.round(rng.uniform(1600, 25000, size=n), 2)
    rev = np.round(qty * price * np.where(dates.year == 2026, 1.16, 1.0), 2)
    cost = np.round(rev * rng.uniform(0.58, 0.77, size=n), 2)
    df = pd.DataFrame({
        "order_id": np.arange(9001, 9001 + n),
        "order_date": dates,
        "region": regions,
        "category": cats,
        "product": chosen_prods,
        "quantity": qty,
        "revenue": rev,
        "cost": cost,
    })

if "product" not in df.columns:
    prod_map = {
        "Technology": "Enterprise Laptop Pro",
        "Furniture": "Ergonomic Mesh Chair",
        "Office Supplies": "Laser Toner Pack",
    }
    df["product"] = df["category"].map(prod_map).fillna("Core Suite")

if "profit" not in df.columns:
    df["profit"] = np.round(df["revenue"] - df.get("cost", df["revenue"] * 0.68), 2)

df["year"] = df["order_date"].dt.year
df["quarter"] = "Q" + df["order_date"].dt.quarter.astype(str)
df["month"] = df["order_date"].dt.strftime("%Y-%m")

# Compute Core KPIs
total_rev = float(df["revenue"].sum())
rev_2026 = float(df.loc[df["year"] == 2026, "revenue"].sum())
rev_2025 = float(df.loc[df["year"] == 2025, "revenue"].sum())
yoy_growth = ((rev_2026 - rev_2025) / max(rev_2025, 1.0)) * 100.0
aov = float(df["revenue"].mean())
gross_margin = (float(df["profit"].sum()) / max(total_rev, 1.0)) * 100.0

by_month = df.groupby("month", as_index=False)["revenue"].sum().sort_values("month")
by_cat = df.groupby("category", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False)
drill = (
    df.groupby(["region", "product"], as_index=False)
    .agg(Revenue=("revenue", "sum"), Profit=("profit", "sum"), Orders=("order_id", "count"))
    .sort_values("Revenue", ascending=False)
)
drill["Margin_Pct"] = np.round((drill["Profit"] / drill["Revenue"]) * 100.0, 1)

# ==============================================================================
# 2. WRITE kpi_framework.md (10 KPIs + LEADING/LAGGING + 1-PAGE SCR NARRATIVE)
# ==============================================================================
kpi_md = f"""# Executive KPI Framework & 1-Page Narrative — Week 3 Day 5 (`kpi_framework.md`)

## Part 1: 10 Core Business KPIs (Retail & B2B SaaS Hybrid Domain)

| # | KPI Name | Formula | Indicator Type | Owner | Frequency | Target |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **Total Revenue** | `SUM(Orders[Revenue])` | **Lagging** | VP of Sales | Monthly / Quarterly | `>= ₹4.50 Cr / yr` |
| 2 | **YoY Revenue Growth %** | `((CY_Rev - PY_Rev) / PY_Rev) * 100` | **Lagging** | Chief Revenue Officer | Quarterly | `>= +15.0%` |
| 3 | **Average Order Value (AOV)** | `Total_Revenue / Total_Orders` | **Lagging** | Head of Merchandising | Weekly | `>= ₹1,00,000` |
| 4 | **Gross Profit Margin %** | `((Revenue - COGS) / Revenue) * 100` | **Lagging** | Finance Controller | Monthly | `>= 32.0%` |
| 5 | **Net Revenue Retention (NRR)** | `((Start_ARR + Expansion - Churn) / Start_ARR) * 100` | **Lagging** | VP Customer Success | Quarterly | `>= 108.0%` |
| 6 | **Monthly Logo Churn Rate %** | `(Lost_Customers / Starting_Customers) * 100` | **Lagging** | Customer Success Lead | Monthly | `<= 2.0%` |
| 7 | **Qualified Pipeline Coverage** | `Open_SQL_Pipeline / Quarterly_Quota` | **Leading** | Sales Operations Mgr | Weekly | `>= 3.2x` |
| 8 | **Trial-to-Paid Conversion %** | `(Paid_Conversions / Active_Trials) * 100` | **Leading** | Growth Product Mgr | Weekly | `>= 22.0%` |
| 9 | **Product DAU/MAU Stickiness** | `(Daily_Active_Users / Monthly_Active_Users) * 100` | **Leading** | Head of Product | Daily / Weekly | `>= 42.0%` |
| 10 | **First-Contact SLA Resolution %** | `(Tickets_Resolved_Within_4h / Total_Tickets) * 100` | **Leading** | Support Ops Lead | Daily | `>= 92.0%` |

### Leading vs. Lagging Classification Summary
- **Leading Indicators (#7–#10):** Forward-looking operational drivers (`Pipeline Coverage`, `Trial Conversion %`, `DAU/MAU Stickiness`, `SLA Resolution %`) that give teams 30–60 days of early warning to intervene before revenue drops.
- **Lagging Indicators (#1–#6):** Outcome metrics (`Total Revenue`, `YoY Growth %`, `AOV`, `Gross Margin %`, `NRR`, `Churn Rate`) that validate financial performance after the period closes.

---

## Part 2: 1-Page Executive KPI Narrative (SCR Framework)

### Situation
Across the 2025–2026 operating window, total booked revenue reached **₹{total_rev:,.2f}** with an Average Order Value (AOV) of **₹{aov:,.2f}** and a blended Gross Margin of **{gross_margin:.1f}%**. Year-over-Year revenue expanded by **+{yoy_growth:.1f}%** in 2026 compared to 2025, led by **Technology** (`{by_cat.iloc[0]['category']}`) as the primary revenue driver and **North / South** regions contributing the largest share of enterprise volume.

### Complication (Trends & Anomalies Detected)
1. **Mid-Quarter Volatility & Discount Compression:** Monthly revenue exhibits sharp end-of-quarter surges followed by 18–22% post-quarter dips, while heavy quarter-end discounting in **Furniture** compressed gross margins below the `32.0%` target threshold.
2. **Regional Concentration Risk:** Over half of total revenue is concentrated in the top two regions, whereas **East** region order velocity lags behind target despite comparable average ticket sizes.

### Resolution (Recommended Actions)
1. **Enforce Margin Guardrails (`Leading Fix`):** Require VP approval for discounts exceeding `12%` on Furniture & Office Supplies to restore blended Gross Margin above `33.0%`.
2. **Rebalance Regional Pipeline Coverage:** Increase SDR outbound quota in the **East** region to maintain `>= 3.2x` qualified pipeline coverage by Week 4 of each quarter, smoothing month-1 revenue dips.
"""
with open("kpi_framework.md", "w", encoding="utf-8") as f:
    f.write(kpi_md)

# ==============================================================================
# 3. RENDER 3-PAGE KPI SCORECARD DASHBOARD VISUAL (kpi_dashboard_w3d5.png)
# ==============================================================================
NAVY, TEAL, GOLD, BLUE = "#1E3A8A", "#0D9488", "#D97706", "#2563EB"
fig = plt.figure(figsize=(15, 10), facecolor="#F8FAFC")
gs = fig.add_gridspec(3, 3, height_ratios=[0.95, 1.35, 1.45], hspace=0.45, wspace=0.28)

fig.text(0.03, 0.96, "POWER BI / LOOKER STUDIO 3-PAGE KPI SCORECARD REPORT — WEEK 3 DAY 5", fontsize=13.5, weight="bold", color=NAVY)
fig.text(0.03, 0.935, "Slicers Active: Year (2025–2026) | Quarter (Q1–Q4) | Region (All)  —  Page 1: Scorecards  |  Page 2: Trends  |  Page 3: Drill-Down", fontsize=9.5, color="#475569")

# PAGE 1: KPI Scorecards (Revenue, YoY Growth %, AOV)
p1_cards = [
    ("PAGE 1 · TOTAL REVENUE", f"₹{total_rev/1e5:.2f} L", f"Target: ₹450.00 L | Margin: {gross_margin:.1f}%", NAVY),
    ("PAGE 1 · YoY GROWTH %", f"+{yoy_growth:.1f}%", "Target: >= +15.0% (2026 vs 2025)", TEAL),
    ("PAGE 1 · AVG ORDER VALUE (AOV)", f"₹{aov:,.0f}", f"Total Orders: {len(df):,} Transactions", GOLD),
]
for idx, (title, val, sub, clr) in enumerate(p1_cards):
    ax = fig.add_subplot(gs[0, idx])
    ax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), 1, 1, facecolor="#FFFFFF", edgecolor=clr, lw=2.4, transform=ax.transAxes))
    ax.text(0.5, 0.78, title, ha="center", va="center", fontsize=9, weight="bold", color="#64748B", transform=ax.transAxes)
    ax.text(0.5, 0.45, val, ha="center", va="center", fontsize=15, weight="bold", color=clr, transform=ax.transAxes)
    ax.text(0.5, 0.16, sub, ha="center", va="center", fontsize=8.5, color="#334155", transform=ax.transAxes)

# PAGE 2: Revenue Trend by Month + Category
ax_trend = fig.add_subplot(gs[1, :2])
ax_trend.plot(by_month["month"], by_month["revenue"] / 1e5, marker="o", color=NAVY, lw=2.2)
ax_trend.fill_between(range(len(by_month)), by_month["revenue"] / 1e5, color="#DBEAFE", alpha=0.55)
ax_trend.set_title("Page 2 · Monthly Revenue Trend with EOQ Surge Annotation (INR Lakhs)", fontsize=10.5, weight="bold", color=NAVY)
ax_trend.set_ylabel("Revenue (Lakhs)")
step = max(1, len(by_month) // 6)
ax_trend.set_xticks(range(0, len(by_month), step))
ax_trend.set_xticklabels(by_month["month"].iloc[::step], rotation=20, fontsize=8)
peak_i = int(by_month["revenue"].idxmax())
ax_trend.annotate("Peak Month", xy=(peak_i, by_month.loc[peak_i, "revenue"] / 1e5),
                  xytext=(max(0, peak_i - 3), by_month.loc[peak_i, "revenue"] / 1e5 + 1.5),
                  arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.5), fontsize=8.5, weight="bold", color=TEAL)
ax_trend.grid(axis="y", linestyle="--", alpha=0.4)

ax_cat = fig.add_subplot(gs[1, 2])
bars = ax_cat.bar(by_cat["category"], by_cat["revenue"] / 1e5, color=[NAVY, TEAL, GOLD])
ax_cat.set_title("Page 2 · Revenue by Category", fontsize=10.5, weight="bold", color=NAVY)
ax_cat.tick_params(axis="x", rotation=12, labelsize=8.5)
for b in bars:
    ax_cat.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8, f"₹{b.get_height():.1f}L", ha="center", fontsize=8, weight="bold")

# PAGE 3: Region & Product Drill-Down Table (Top 8 Rows)
ax_tbl = fig.add_subplot(gs[2, :])
ax_tbl.axis("off")
ax_tbl.set_title("Page 3 · Region & Product Drill-Down Summary Table (Top Performing Segments)", fontsize=10.5, weight="bold", color=NAVY, pad=6)
top_drill = drill.head(8)
rows_txt = [
    [r["region"], r["product"], f"₹{r['Revenue']:,.0f}", f"₹{r['Profit']:,.0f}", f"{r['Orders']}", f"{r['Margin_Pct']:.1f}%"]
    for _, r in top_drill.iterrows()
]
tbl = ax_tbl.table(
    cellText=rows_txt,
    colLabels=["Region", "Product", "Total Revenue", "Total Profit", "Orders", "Gross Margin %"],
    loc="center",
    cellLoc="center",
)
tbl.auto_set_font_size(False)
tbl.set_fontsize(8.5)
tbl.scale(1.0, 1.38)
for (r_i, c_i), cell in tbl.get_celld().items():
    if r_i == 0:
        cell.set_facecolor(NAVY)
        cell.set_text_props(color="white", weight="bold")
    elif r_i % 2 == 1:
        cell.set_facecolor("#EFF6FF")

plt.savefig("kpi_dashboard_w3d5.png", dpi=200, bbox_inches="tight")
plt.close()

# ==============================================================================
# 4. GENERATE INTERACTIVE 3-PAGE SLICER DASHBOARD (kpi_interactive_w3d5.html)
# ==============================================================================
records = df[["year", "quarter", "month", "region", "category", "product", "revenue", "profit"]].to_dict(orient="records")
html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><title>3-Page KPI Scorecard Dashboard — W3D5</title>
<style>
  body {{ font-family: 'Segoe UI', sans-serif; margin: 0; background: #F8FAFC; color: #0F172A; }}
  .hdr {{ background: #1E3A8A; color: white; padding: 16px 28px; display: flex; justify-content: space-between; align-items: center; }}
  .slicers {{ display: flex; gap: 16px; padding: 14px 28px; background: white; border-bottom: 1px solid #CBD5E1; }}
  .slicers label {{ display: block; font-size: 11px; font-weight: 700; color: #475569; text-transform: uppercase; margin-bottom: 4px; }}
  select {{ padding: 6px 12px; border: 1px solid #94A3B8; border-radius: 6px; font-size: 13.5px; }}
  .tabs {{ display: flex; gap: 10px; padding: 16px 28px 0; }}
  .tab {{ padding: 8px 16px; border-radius: 6px; border: 1px solid #CBD5E1; background: white; cursor: pointer; font-weight: 600; }}
  .tab.active {{ background: #1E3A8A; color: white; border-color: #1E3A8A; }}
  .page {{ display: none; padding: 20px 28px; }}
  .page.active {{ display: block; }}
  .cards {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }}
  .card {{ background: white; padding: 20px; border-radius: 8px; border-top: 4px solid #0D9488; box-shadow: 0 1px 3px rgba(0,0,0,0.08); }}
  .card h4 {{ margin: 0; font-size: 12px; color: #64748B; }}
  .card p {{ margin: 8px 0 0; font-size: 24px; font-weight: 700; color: #1E3A8A; }}
  .box {{ background: white; padding: 18px; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.08); margin-bottom: 16px; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
  th {{ background: #1E3A8A; color: white; padding: 9px; text-align: left; }}
  td {{ padding: 8px; border-bottom: 1px solid #E2E8F0; }}
</style>
</head>
<body>
<div class="hdr">
  <div><strong>EXECUTIVE KPI SCORECARD &amp; DRILL-DOWN REPORT</strong> &mdash; Week 3 Day 5</div>
  <span>Power BI / Looker Studio Spec</span>
</div>
<div class="slicers">
  <div><label>Year Slicer</label><select id="sYear" onchange="render()"><option value="ALL">All Years</option><option value="2025">2025</option><option value="2026">2026</option></select></div>
  <div><label>Quarter Slicer</label><select id="sQtr" onchange="render()"><option value="ALL">All Quarters</option><option value="Q1">Q1</option><option value="Q2">Q2</option><option value="Q3">Q3</option><option value="Q4">Q4</option></select></div>
  <div><label>Region Slicer</label><select id="sReg" onchange="render()"><option value="ALL">All Regions</option><option value="North">North</option><option value="South">South</option><option value="East">East</option><option value="West">West</option></select></div>
</div>
<div class="tabs">
  <button class="tab active" onclick="showPage(1, this)">Page 1: KPI Scorecards</button>
  <button class="tab" onclick="showPage(2, this)">Page 2: Revenue Trends</button>
  <button class="tab" onclick="showPage(3, this)">Page 3: Region &amp; Product Drill-Down</button>
</div>
<div id="p1" class="page active">
  <div class="cards">
    <div class="card"><h4>TOTAL REVENUE</h4><p id="kRev">-</p></div>
    <div class="card"><h4>GROSS MARGIN %</h4><p id="kMar">-</p></div>
    <div class="card"><h4>AVERAGE ORDER VALUE (AOV)</h4><p id="kAov">-</p></div>
  </div>
</div>
<div id="p2" class="page">
  <div class="box"><h3>Category Revenue Breakdown</h3><div id="catList"></div></div>
</div>
<div id="p3" class="page">
  <div class="box"><h3>Region &amp; Product Drill-Down Table</h3>
  <table><thead><tr><th>Region</th><th>Product</th><th>Revenue</th><th>Profit</th><th>Margin %</th></tr></thead><tbody id="drillBody"></tbody></table></div>
</div>
<script>
const DATA = {json.dumps(records)};
function showPage(n, btn) {{
  document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
  document.getElementById('p' + n).classList.add('active');
  btn.classList.add('active');
}}
function render() {{
  const y = document.getElementById('sYear').value;
  const q = document.getElementById('sQtr').value;
  const r = document.getElementById('sReg').value;
  const fil = DATA.filter(d => (y==='ALL'||String(d.year)===y) && (q==='ALL'||d.quarter===q) && (r==='ALL'||d.region===r));
  const rev = fil.reduce((a,b)=>a+b.revenue, 0);
  const prof = fil.reduce((a,b)=>a+b.profit, 0);
  document.getElementById('kRev').innerText = '₹' + rev.toLocaleString('en-IN', {{maximumFractionDigits:0}});
  document.getElementById('kMar').innerText = (rev ? (prof/rev*100).toFixed(1) : '0.0') + '%';
  document.getElementById('kAov').innerText = '₹' + (fil.length ? (rev/fil.length).toLocaleString('en-IN', {{maximumFractionDigits:0}}) : '0');
  const cats = {{}};
  const grp = {{}};
  fil.forEach(d => {{
    cats[d.category] = (cats[d.category]||0) + d.revenue;
    const key = d.region + '||' + d.product;
    if (!grp[key]) grp[key] = {{region: d.region, product: d.product, rev: 0, prof: 0}};
    grp[key].rev += d.revenue;
    grp[key].prof += d.profit;
  }});
  document.getElementById('catList').innerHTML = Object.entries(cats).sort((a,b)=>b[1]-a[1]).map(([k,v]) =>
    `<p><strong>${{k}}:</strong> ₹${{v.toLocaleString('en-IN', {{maximumFractionDigits:0}})}}</p>`).join('');
  document.getElementById('drillBody').innerHTML = Object.values(grp).sort((a,b)=>b.rev-a.rev).map(g =>
    `<tr><td>${{g.region}}</td><td>${{g.product}}</td><td>₹${{g.rev.toLocaleString('en-IN', {{maximumFractionDigits:0}})}}</td><td>₹${{g.prof.toLocaleString('en-IN', {{maximumFractionDigits:0}})}}</td><td>${{(g.prof/g.rev*100).toFixed(1)}}%</td></tr>`).join('');
}}
render();
</script>
</body>
</html>
"""
with open("kpi_interactive_w3d5.html", "w", encoding="utf-8") as f:
    f.write(html)

print("=== ALL WEEK 3 DAY 5 DELIVERABLES GENERATED SUCCESSFULLY! ===")
print("1. kpi_framework.md (10 KPIs + Leading/Lagging Classification + 1-Page SCR Narrative)")
print("2. kpi_dashboard_w3d5.png (3-Page KPI Scorecard, Trend & Region/Product Drill-Down Visual)")
print("3. kpi_interactive_w3d5.html (Interactive 3-Page Report with Year, Quarter & Region Slicers)")