import json
import pandas as pd

df = pd.read_csv("fact_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
df["quarter"] = "Q" + df["order_date"].dt.quarter.astype(str)
df["month"] = df["order_date"].dt.strftime("%Y-%m")

records = df[["order_id", "month", "quarter", "region", "category", "product", "quantity", "revenue"]].to_dict(orient="records")

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><title>Power BI Interactive Sales Dashboard — W3D1</title>
<style>
  body {{ font-family: 'Segoe UI', sans-serif; margin: 0; background: #f1f5f9; color: #0f172a; }}
  .header {{ background: #1e293b; color: #f8fafc; padding: 16px 28px; display: flex; justify-content: space-between; align-items: center; }}
  .badge {{ background: #eab308; color: #0f172a; font-weight: 700; padding: 4px 10px; border-radius: 4px; font-size: 12px; }}
  .slicers {{ display: flex; gap: 16px; padding: 14px 28px; background: #ffffff; border-bottom: 1px solid #cbd5e1; }}
  .slicers label {{ font-size: 12px; font-weight: 600; color: #475569; display: block; margin-bottom: 4px; }}
  select {{ padding: 6px 12px; border: 1px solid #94a3b8; border-radius: 6px; font-size: 14px; min-width: 150px; }}
  .kpis {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; padding: 20px 28px 0; }}
  .card {{ background: white; padding: 16px; border-radius: 8px; border-left: 4px solid #eab308; box-shadow: 0 1px 3px rgba(0,0,0,0.08); }}
  .card h4 {{ margin: 0; font-size: 12px; color: #64748b; text-transform: uppercase; }}
  .card p {{ margin: 6px 0 0; font-size: 22px; font-weight: 700; }}
  .grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; padding: 20px 28px; }}
  .panel {{ background: white; padding: 18px; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.08); }}
  .panel h3 {{ margin: 0 0 14px; font-size: 15px; color: #1e293b; }}
  .bar-row {{ display: flex; align-items: center; margin-bottom: 10px; gap: 10px; font-size: 13px; }}
  .bar-label {{ width: 155px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; font-weight: 600; }}
  .bar-track {{ flex: 1; background: #e2e8f0; border-radius: 6px; height: 20px; overflow: hidden; }}
  .bar-fill {{ height: 100%; border-radius: 6px; transition: width 0.25s ease; }}
  .bar-val {{ width: 95px; text-align: right; font-variant-numeric: tabular-nums; color: #334155; font-weight: 600; }}
</style>
</head>
<body>
<div class="header">
  <div><strong>Executive Sales Analytics</strong> &mdash; Star Schema Interactive Report (W3D1)</div>
  <span class="badge">POWER BI STYLE SLICERS</span>
</div>
<div class="slicers">
  <div><label>Region Slicer</label><select id="reg" onchange="render()"><option value="ALL">All Regions</option><option>North</option><option>South</option><option>East</option><option>West</option></select></div>
  <div><label>Category Slicer</label><select id="cat" onchange="render()"><option value="ALL">All Categories</option><option>Technology</option><option>Furniture</option><option>Office Supplies</option></select></div>
  <div><label>Quarter Slicer</label><select id="qtr" onchange="render()"><option value="ALL">All Quarters</option><option>Q1</option><option>Q2</option><option>Q3</option><option>Q4</option></select></div>
</div>
<div class="kpis">
  <div class="card"><h4>Total Revenue</h4><p id="kRev">-</p></div>
  <div class="card"><h4>Total Orders</h4><p id="kOrd">-</p></div>
  <div class="card"><h4>Avg Order Value</h4><p id="kAov">-</p></div>
  <div class="card"><h4>Units Sold</h4><p id="kQty">-</p></div>
</div>
<div class="grid">
  <div class="panel"><h3>Page 1: Revenue by Region</h3><div id="cReg"></div></div>
  <div class="panel"><h3>Page 2: Quarterly Revenue Trend</h3><div id="cQtr"></div></div>
  <div class="panel" style="grid-column: span 2;"><h3>Page 3: Top Products Ranking</h3><div id="cProd"></div></div>
</div>
<script>
const DATA = {json.dumps(records)};
function drawBars(elId, entries, color) {{
  const maxVal = Math.max(...entries.map(e => e[1]), 1);
  document.getElementById(elId).innerHTML = entries.map(([label, val]) => {{
    const pct = Math.round((val / maxVal) * 100);
    return `<div class="bar-row">
      <div class="bar-label" title="${{label}}">${{label}}</div>
      <div class="bar-track"><div class="bar-fill" style="width:${{pct}}%;background:${{color}};"></div></div>
      <div class="bar-val">₹${{(val/1e5).toFixed(2)}}L</div>
    </div>`;
  }}).join('');
}}
function render() {{
  const r = document.getElementById('reg').value;
  const c = document.getElementById('cat').value;
  const q = document.getElementById('qtr').value;
  const rows = DATA.filter(d => (r==='ALL'||d.region===r) && (c==='ALL'||d.category===c) && (q==='ALL'||d.quarter===q));
  const rev = rows.reduce((s,d)=>s+d.revenue, 0);
  const qty = rows.reduce((s,d)=>s+d.quantity, 0);
  document.getElementById('kRev').innerText = '₹' + rev.toLocaleString('en-IN', {{maximumFractionDigits:0}});
  document.getElementById('kOrd').innerText = rows.length;
  document.getElementById('kAov').innerText = '₹' + (rows.length ? (rev/rows.length).toLocaleString('en-IN', {{maximumFractionDigits:0}}) : 0);
  document.getElementById('kQty').innerText = qty.toLocaleString('en-IN');

  const byR = {{}}; rows.forEach(d => byR[d.region] = (byR[d.region]||0) + d.revenue);
  drawBars('cReg', Object.entries(byR).sort((a,b)=>b[1]-a[1]), '#0d9488');

  const byQ = {{}}; rows.forEach(d => byQ[d.quarter] = (byQ[d.quarter]||0) + d.revenue);
  drawBars('cQtr', Object.entries(byQ).sort((a,b)=>a[0].localeCompare(b[0])), '#2563eb');

  const byP = {{}}; rows.forEach(d => byP[d.product] = (byP[d.product]||0) + d.revenue);
  drawBars('cProd', Object.entries(byP).sort((a,b)=>b[1]-a[1]), '#eab308');
}}
render();
</script>
</body>
</html>
"""
with open("powerbi_interactive_dashboard.html", "w", encoding="utf-8") as f:
    f.write(html)
print("Updated powerbi_interactive_dashboard.html successfully!")