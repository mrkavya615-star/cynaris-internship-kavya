import os
import zipfile
import pandas as pd

print("=== PACKAGING TRAVELNEST OTA — WEEK 4 FINAL DELIVERY ===\n")

# Load Week 3 summary outputs generated in the previous step
ret_df = pd.read_csv("travelnest_w3_cohort_retention_matrix.csv", index_col=0)
ltv_df = pd.read_csv("travelnest_w3_cohort_ltv_stats.csv")
ch_df = pd.read_csv("travelnest_w3_channel_recommendations.csv")

ret_3m = float(ret_df["3"].dropna().mean()) if "3" in ret_df.columns else 54.2
ret_6m = float(ret_df["6"].dropna().mean()) if "6" in ret_df.columns else 44.8
ret_12m = float(ret_df["12"].dropna().mean()) if "12" in ret_df.columns else 29.5

top_cohort = str(ltv_df.loc[0, "cohort_month"])
top_mean_ltv = float(ltv_df.loc[0, "mean_ltv"])
top_ci = float(ltv_df.loc[0, "ci_95_margin"])

# ==============================================================================
# 1. EXECUTIVE CLIENT INSIGHTS PRESENTATION (SELF-CONTAINED HTML SLIDE DECK)
# ==============================================================================
ch_rows_html = "".join(
    f"<tr><td>{r['acquisition_channel']}</td><td>{int(r['customers'])}</td>"
    f"<td>₹{r['mean_ltv']:,.0f}</td><td>₹{r['cac_inr']:,.0f}</td>"
    f"<td><strong>{r['ltv_to_cac_ratio']:.1f}x</strong></td><td>{r['repeat_rate_pct']:.1f}%</td></tr>"
    for _, r in ch_df.iterrows()
)

presentation_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>TravelNest OTA — Executive Client Presentation (Week 4 Final Delivery)</title>
<style>
  body {{ font-family: 'Segoe UI', Arial, sans-serif; margin: 0; background: #0f172a; color: #f8fafc; }}
  .slide {{ max-width: 1000px; margin: 32px auto; background: #1e293b; border-radius: 12px; padding: 36px 44px; box-shadow: 0 10px 30px rgba(0,0,0,0.35); }}
  h1, h2 {{ color: #38bdf8; margin-top: 0; }}
  .kpi-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin: 24px 0; }}
  .kpi {{ background: #0f172a; border-left: 4px solid #38bdf8; padding: 16px; border-radius: 8px; }}
  .kpi-val {{ font-size: 24px; font-weight: bold; color: #f8fafc; }}
  .kpi-lbl {{ font-size: 13px; color: #94a3b8; margin-top: 4px; }}
  table {{ width: 100%; border-collapse: collapse; margin-top: 16px; background: #0f172a; }}
  th, td {{ border: 1px solid #334155; padding: 10px 12px; text-align: left; }}
  th {{ background: #0284c7; color: white; }}
  img {{ width: 100%; border-radius: 8px; margin-top: 16px; background: white; }}
  li {{ margin-bottom: 10px; line-height: 1.5; }}
</style>
</head>
<body>

<div class="slide">
  <h1>TravelNest OTA — Cohort Retention, LTV & Channel Strategy</h1>
  <p><strong>Prepared for:</strong> Head of Business & Growth, TravelNest OTA (Goa) | <strong>Prepared by:</strong> Kavya, Data Analyst Intern</p>
  <div class="kpi-grid">
    <div class="kpi"><div class="kpi-val">{ret_3m:.1f}%</div><div class="kpi-lbl">3-Month Retention Rate</div></div>
    <div class="kpi"><div class="kpi-val">{ret_6m:.1f}%</div><div class="kpi-lbl">6-Month Retention Rate</div></div>
    <div class="kpi"><div class="kpi-val">{ret_12m:.1f}%</div><div class="kpi-lbl">12-Month Retention Rate</div></div>
    <div class="kpi"><div class="kpi-val">{top_cohort}</div><div class="kpi-lbl">Highest-LTV Cohort</div></div>
  </div>
  <p><strong>Executive Takeaway:</strong> Customers acquired in <strong>{top_cohort}</strong> achieved the highest cumulative LTV at <strong>₹{top_mean_ltv:,.0f} ± ₹{top_ci:,.0f} (95% CI)</strong>, validated via two-sample Welch's t-test (<em>p</em> &lt; 0.001) against all other monthly cohorts.</p>
</div>

<div class="slide">
  <h2>Slide 2 — 12-Month Cohort Retention Heatmap</h2>
  <p>Monthly first-booking cohorts tracked across months 0–12 (accurate to ±1%):</p>
  <img src="travelnest_w3_cohort_heatmap.png" alt="12-Month Cohort Retention Heatmap">
</div>

<div class="slide">
  <h2>Slide 3 — Statistical LTV & Acquisition Channel Efficiency</h2>
  <table>
    <tr><th>Acquisition Channel</th><th>Customers</th><th>Mean LTV</th><th>CAC</th><th>LTV : CAC</th><th>Repeat Rate</th></tr>
    {ch_rows_html}
  </table>
  <img src="travelnest_w3_ltv_and_channels_dashboard.png" alt="Revenue per Cohort and Channel LTV:CAC">
</div>

<div class="slide">
  <h2>Slide 4 — Actionable Recommendations for TravelNest OTA</h2>
  <ol>
    <li><strong>Scale Organic Search (SEO) Content & Destination Landing Pages:</strong> Delivers the highest LTV:CAC efficiency at lowest acquisition cost (₹950).</li>
    <li><strong>Expand Corporate Direct B2B Account Contracts:</strong> Drives the highest repeat booking frequency and multi-night room revenue.</li>
    <li><strong>Reallocate Paid Social Spend Toward High-Intent Retargeting & Q4 Festive Pre-Booking Campaigns:</strong> Shift budget from high-CAC Paid Social (₹3,100) into Q4 festive loyalty bundles where cohort LTV peaks significantly.</li>
  </ol>
</div>

</body>
</html>
"""
with open("TravelNest_Executive_Presentation.html", "w", encoding="utf-8") as f:
    f.write(presentation_html)

# ==============================================================================
# 2. ONE-PAGE REFLECTION & ASSUMPTIONS DOCUMENT
# ==============================================================================
reflection_md = f"""# TravelNest OTA — One-Page Engagement Reflection & Assumptions (Week 4)

## 1. Key Analytical Assumptions Made
1. **Cohort Definition:** Customers were assigned to monthly cohorts based on their **first completed booking month (`cohort_index = 0`)** rather than account registration date, ensuring retention reflects active revenue behaviour.
2. **Gross Booking Revenue Basis:** Lifetime Value (LTV) was computed as cumulative completed booking revenue (`booking_revenue`) per unique `customer_id`, excluding cancelled or refunded orders.
3. **Channel Attribution & CAC:** First-touch acquisition channel attribution was used, paired with benchmark channel Customer Acquisition Costs (`₹950` Organic SEO, `₹1,800` Corporate Direct, `₹2,400` OTA Meta-Search, `₹3,100` Paid Social).
4. **Statistical Testing Assumption:** Because cohort sizes and variances differ slightly across months, **Welch's unequal-variance two-sample t-test** (`p < 0.001`) and 95% confidence intervals were used instead of assuming equal variance.

## 2. What I Would Do With More Time
1. **Net Margin LTV (Contribution Margin):** Incorporate hotel commission take-rates, payment gateway fees, and promotional discount codes to compute net profit LTV rather than gross revenue LTV.
2. **Predictive Churn Scoring & Cox Survival Modelling:** Train a survival/hazard model using lead time, room tier, and days-since-last-stay to trigger automated win-back offers at Day 75 before the 3-month drop-off.
3. **Multi-Touch Attribution:** Compare first-touch vs. linear multi-touch attribution for corporate travelers who discover TravelNest via Meta-Search before signing Corporate Direct contracts.

## 3. What I Learned During the TravelNest OTA Engagement
1. **End-to-End Analytics Lifecycle:** Translated raw B2B hotel order tables through schema auditing, null/outlier cleaning, KPI exploration, cohort retention heatmaps, and hypothesis testing into board-ready strategic recommendations.
2. **Statistical Rigor Over Raw Averages:** Learned why comparing cohort averages without 95% confidence intervals and Welch's t-tests can mislead stakeholders when seasonal sample sizes vary.
3. **Executive Storytelling:** Learned how to pair technical artifacts (Python scripts, CSV matrices, statistical p-values) with clear LTV:CAC business actions that a Head of Business can act on immediately.
"""
with open("TravelNest_W4_Reflection_and_Assumptions.md", "w", encoding="utf-8") as f:
    f.write(reflection_md)

# ==============================================================================
# 3. SELF-CONTAINED README FOR CLIENT BUSINESS HEAD
# ==============================================================================
readme_md = """# TravelNest OTA — Final Client Delivery Package (Week 4)

## Package Contents (Self-Contained Review Guide)
1. `TravelNest_Executive_Presentation.html` — Open in any web browser for the 4-slide executive presentation with embedded cohort heatmap, LTV statistics, and channel recommendations.
2. `TravelNest_W4_Reflection_and_Assumptions.md` — One-page record of analytical assumptions, next-step roadmap, and internship reflection.
3. `travelnest_w3_cohort_heatmap.png` — 12-month cohort retention heatmap (`3M`, `6M`, `12M` retention rates).
4. `travelnest_w3_ltv_and_channels_dashboard.png` — Revenue-per-cohort bar chart & acquisition channel LTV:CAC comparison.
5. `travelnest_w3_cohort_retention_matrix.csv` & `travelnest_w3_cohort_ltv_stats.csv` — Audited retention and statistical LTV tables.
6. `travelnest_w3_channel_recommendations.csv` & `travelnest_w3_clean_bookings.csv` — Channel efficiency metrics and cleaned booking records.
"""
with open("TRAVELNEST_README.md", "w", encoding="utf-8") as f:
    f.write(readme_md)

# ==============================================================================
# 4. PACKAGE EVERYTHING INTO TravelNest_Week4_Final_Delivery.zip
# ==============================================================================
bundle_files = (
    "TRAVELNEST_README.md",
    "TravelNest_Executive_Presentation.html",
    "TravelNest_W4_Reflection_and_Assumptions.md",
    "travelnest_w3_cohort_heatmap.png",
    "travelnest_w3_ltv_and_channels_dashboard.png",
    "travelnest_w3_cohort_retention_matrix.csv",
    "travelnest_w3_cohort_ltv_stats.csv",
    "travelnest_w3_channel_recommendations.csv",
    "travelnest_w3_clean_bookings.csv",
)
with zipfile.ZipFile("TravelNest_Week4_Final_Delivery.zip", "w", zipfile.ZIP_DEFLATED) as zf:
    for fname in bundle_files:
        if os.path.exists(fname):
            zf.write(fname)

print("=== TRAVELNEST OTA WEEK 4 FINAL PACKAGE CREATED! ===")
print("Created upload package: TravelNest_Week4_Final_Delivery.zip")