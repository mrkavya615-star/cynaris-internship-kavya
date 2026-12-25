import os
import numpy as np
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import ColorScaleRule, CellIsRule
from openpyxl.chart import BarChart, Reference

print("=== STARTING WEEK 3 DAY 3: EXCEL PIVOTTABLES, POWER QUERY & DASHBOARD ===\n")

# 1. SIMULATE POWER QUERY MULTI-CSV INGESTION & TRANSFORMATION
rng = np.random.default_rng(303)
regions = ("North", "South", "East", "West")
categories = ("Technology", "Furniture", "Office Supplies")
products = {
    "Technology": ("Enterprise Laptop Pro", "Cloud Router X1", "4K Monitor Ultra"),
    "Furniture": ("Ergonomic Mesh Chair", "Standing Desk Pro", "Conference Table"),
    "Office Supplies": ("Laser Toner Pack", "A4 Paper Box", "Smart Whiteboard"),
}

os.makedirs("w3d3_regional_csvs", exist_ok=True)
combined_frames = []

for idx, reg in enumerate(regions):
    n_reg = 120
    dates = pd.to_datetime(rng.choice(pd.date_range("2025-01-01", "2026-12-31", freq="D"), size=n_reg))
    cats = rng.choice(categories, size=n_reg, p=(0.45, 0.30, 0.25))
    prods = [rng.choice(products[c]) for c in cats]
    qty = rng.integers(1, 14, size=n_reg)
    price = np.round(rng.uniform(1600, 25000, size=n_reg), 2)
    yoy_factor = np.where(dates.year == 2026, 1.16, 1.0)
    rev = np.round(qty * price * yoy_factor, 2)
    cost = np.round(rev * rng.uniform(0.58, 0.77, size=n_reg), 2)

    df_reg = pd.DataFrame({
        "order_id": np.arange(9001 + idx * 200, 9001 + idx * 200 + n_reg),
        "order_date": dates,
        "region": reg,
        "category": cats,
        "product": prods,
        "quantity": qty,
        "unit_price": price,
        "revenue": rev,
        "cost": cost,
    })
    df_reg.to_csv(f"w3d3_regional_csvs/{reg.lower()}_sales.csv", index=False)
    combined_frames.append(df_reg)

pq_df = pd.concat(combined_frames, ignore_index=True).sort_values(["order_date", "order_id"]).reset_index(drop=True)
pq_df["year"] = pq_df["order_date"].dt.year
pq_df["quarter"] = "Q" + pq_df["order_date"].dt.quarter.astype(str)
pq_df["year_quarter"] = pq_df["year"].astype(str) + "-" + pq_df["quarter"]
pq_df["profit"] = np.round(pq_df["revenue"] - pq_df["cost"], 2)
pq_df["margin_pct"] = np.round((pq_df["profit"] / pq_df["revenue"]) * 100.0, 2)

if not os.path.exists("clean_data.csv"):
    pq_df.to_csv("clean_data.csv", index=False)

# 2. BUILD PIVOT TABLES (REGION x PRODUCT x QUARTER & REGION x CATEGORY)
piv_rpq = (
    pq_df.groupby(["region", "product", "quarter"], as_index=False)
    .agg(
        total_revenue=("revenue", "sum"),
        total_cost=("cost", "sum"),
        total_profit=("profit", "sum"),
        orders=("order_id", "count"),
    )
)
piv_rpq["margin_pct"] = np.round((piv_rpq["total_profit"] / piv_rpq["total_revenue"]) * 100.0, 2)

yoy_rp = pq_df.pivot_table(values="revenue", index=["region", "product"], columns="year", aggfunc="sum").reset_index()
yoy_rp["yoy_growth_pct"] = np.round(((yoy_rp[2026] - yoy_rp[2025]) / yoy_rp[2025]) * 100.0, 2)
piv_rpq = piv_rpq.merge(yoy_rp[["region", "product", "yoy_growth_pct"]], on=["region", "product"], how="left")

piv_rc = pq_df.pivot_table(values="revenue", index="region", columns="category", aggfunc="sum", fill_value=0).round(2)
piv_rc["Total_Revenue"] = piv_rc.sum(axis=1).round(2)

piv_qtr = pq_df.pivot_table(values="revenue", index="quarter", columns="year", aggfunc="sum", fill_value=0).round(2)

# 3. CREATE MULTI-SHEET EXCEL WORKBOOK (analysis_workbook.xlsx)
wb = Workbook()
hdr_fill = PatternFill("solid", fgColor="1E3A8A")
sub_fill = PatternFill("solid", fgColor="DBEAFE")
kpi_fill = PatternFill("solid", fgColor="F8FAFC")
hdr_font = Font(color="FFFFFF", bold=True, size=11)
title_font = Font(color="0F172A", bold=True, size=14)
bold_font = Font(bold=True, size=11)
thin_border = Border(
    left=Side(style="thin", color="CBD5E1"),
    right=Side(style="thin", color="CBD5E1"),
    top=Side(style="thin", color="CBD5E1"),
    bottom=Side(style="thin", color="CBD5E1"),
)

def style_header_row(ws, row_idx, max_col):
    for c in range(1, max_col + 1):
        cell = ws.cell(row=row_idx, column=c)
        cell.fill = hdr_fill
        cell.font = hdr_font
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = thin_border

def auto_fit(ws):
    for col in ws.columns:
        max_len = max(len(str(cell.value or "")) for cell in col)
        ws.column_dimensions[col[0].column_letter].width = min(max_len + 4, 28)

# --- SHEET 1: Project1_CrossTab_Dashboard ---
ws_dash = wb.active
ws_dash.title = "Project1_CrossTab_Dashboard"
ws_dash["A1"] = "EXCEL CROSS-TAB ANALYSIS & EXECUTIVE PIVOT DASHBOARD (W3D3)"
ws_dash["A1"].font = title_font
ws_dash["A2"] = "Power Query Combined Multi-CSV Data | Region x Category Pivot & YoY Quarterly Comparison"
ws_dash["A2"].font = Font(italic=True, color="475569", size=10)

kpis = [
    ("Total Revenue (INR)", float(pq_df["revenue"].sum()), "₹#,##0"),
    ("Total Profit (INR)", float(pq_df["profit"].sum()), "₹#,##0"),
    ("Avg Profit Margin %", float(pq_df["margin_pct"].mean()) / 100.0, "0.00%"),
    ("Total Orders", int(len(pq_df)), "#,##0"),
]
for i, (label, val, num_fmt) in enumerate(kpis):
    col_idx = i * 2 + 1
    c_lbl = ws_dash.cell(row=4, column=col_idx, value=label)
    c_val = ws_dash.cell(row=5, column=col_idx, value=val)
    c_lbl.fill = sub_fill
    c_lbl.font = Font(bold=True, size=10, color="1E3A8A")
    c_val.fill = kpi_fill
    c_val.font = Font(bold=True, size=13, color="0F172A")
    c_val.number_format = num_fmt
    c_lbl.border = thin_border
    c_val.border = thin_border

ws_dash["A7"] = "Pivot Table 1: Region x Category Revenue (INR)"
ws_dash["A7"].font = bold_font
rc_headers = ["Region"] + list(piv_rc.columns)
for c_i, h in enumerate(rc_headers, start=1):
    ws_dash.cell(row=8, column=c_i, value=h)
style_header_row(ws_dash, 8, len(rc_headers))

for r_i, (reg_name, row_vals) in enumerate(piv_rc.iterrows(), start=9):
    ws_dash.cell(row=r_i, column=1, value=reg_name).font = bold_font
    for c_i, v in enumerate(row_vals, start=2):
        cell = ws_dash.cell(row=r_i, column=c_i, value=float(v))
        cell.number_format = "₹#,##0"
        cell.border = thin_border

ws_dash.conditional_formatting.add(
    "E9:E12",
    ColorScaleRule(start_type="min", start_color="FEF08A", end_type="max", end_color="86EFAC"),
)

ws_dash["A15"] = "Pivot Table 2: Quarterly Revenue by Year (2025 vs 2026)"
ws_dash["A15"].font = bold_font
q_headers = ["Quarter", "2025 Revenue", "2026 Revenue"]
for c_i, h in enumerate(q_headers, start=1):
    ws_dash.cell(row=16, column=c_i, value=h)
style_header_row(ws_dash, 16, len(q_headers))

for r_i, (q_name, row_vals) in enumerate(piv_qtr.iterrows(), start=17):
    ws_dash.cell(row=r_i, column=1, value=q_name).font = bold_font
    for c_i, yr in enumerate([2025, 2026], start=2):
        cell = ws_dash.cell(row=r_i, column=c_i, value=float(row_vals[yr]))
        cell.number_format = "₹#,##0"
        cell.border = thin_border

chart1 = BarChart()
chart1.type = "col"
chart1.style = 10
chart1.grouping = "clustered"
chart1.title = "Revenue by Region & Product Category"
chart1.y_axis.title = "Revenue (INR)"
chart1.x_axis.title = "Region"
data_ref1 = Reference(ws_dash, min_col=2, min_row=8, max_col=4, max_row=12)
cats_ref1 = Reference(ws_dash, min_col=1, min_row=9, max_row=12)
chart1.add_data(data_ref1, titles_from_data=True)
chart1.set_categories(cats_ref1)
chart1.width = 16
chart1.height = 9
ws_dash.add_chart(chart1, "G7")

chart2 = BarChart()
chart2.type = "col"
chart2.style = 11
chart2.grouping = "clustered"
chart2.title = "Quarterly Revenue Comparison (2025 vs 2026)"
chart2.y_axis.title = "Revenue (INR)"
chart2.x_axis.title = "Quarter"
data_ref2 = Reference(ws_dash, min_col=2, min_row=16, max_col=3, max_row=20)
cats_ref2 = Reference(ws_dash, min_col=1, min_row=17, max_row=20)
chart2.add_data(data_ref2, titles_from_data=True)
chart2.set_categories(cats_ref2)
chart2.width = 16
chart2.height = 9
ws_dash.add_chart(chart2, "G24")
auto_fit(ws_dash)

# --- SHEET 2: Pivot_Region_Product_Qtr ---
ws_piv = wb.create_sheet("Pivot_Region_Product_Qtr")
ws_piv.auto_filter.ref = f"A1:I{len(piv_rpq)+1}"
piv_headers = ["Region", "Product", "Quarter", "Total Revenue", "Total Cost", "Total Profit", "Orders", "Margin %", "YoY Growth %"]
ws_piv.append(piv_headers)
style_header_row(ws_piv, 1, len(piv_headers))

for row in piv_rpq.itertuples(index=False):
    ws_piv.append(list(row))

for r in range(2, len(piv_rpq) + 2):
    for c in (4, 5, 6):
        ws_piv.cell(row=r, column=c).number_format = "₹#,##0.00"
    ws_piv.cell(row=r, column=8).number_format = '0.00"%"'
    ws_piv.cell(row=r, column=9).number_format = '0.00"%"'

ws_piv.conditional_formatting.add(
    f"H2:H{len(piv_rpq)+1}",
    CellIsRule(operator="greaterThanOrEqual", formula=["30"], fill=PatternFill("solid", fgColor="DCFCE7")),
)
ws_piv.conditional_formatting.add(
    f"H2:H{len(piv_rpq)+1}",
    CellIsRule(operator="lessThan", formula=["25"], fill=PatternFill("solid", fgColor="FEE2E2")),
)
auto_fit(ws_piv)

# --- SHEET 3: PowerQuery_CleanData ---
ws_pq = wb.create_sheet("PowerQuery_CleanData")
ws_pq.auto_filter.ref = f"A1:N{len(pq_df)+1}"
pq_export = pq_df.copy()
pq_export["order_date"] = pq_export["order_date"].dt.strftime("%Y-%m-%d")
pq_headers = list(pq_export.columns)
ws_pq.append(pq_headers)
style_header_row(ws_pq, 1, len(pq_headers))

for row in pq_export.itertuples(index=False):
    ws_pq.append(list(row))
auto_fit(ws_pq)

wb.save("analysis_workbook.xlsx")
print("=== ALL WEEK 3 DAY 3 DELIVERABLES GENERATED SUCCESSFULLY! ===")
print("1. analysis_workbook.xlsx (3 sheets: Project1_CrossTab_Dashboard, Pivot_Region_Product_Qtr, PowerQuery_CleanData)")
print("2. Embedded Excel charts, calculated Margin % & YoY Growth % fields, AutoFilter slicers, and KPI conditional formatting")
print("3. w3d3_regional_csvs/ (north_sales.csv, south_sales.csv, east_sales.csv, west_sales.csv)")