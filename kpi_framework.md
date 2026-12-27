# Executive KPI Framework & 1-Page Narrative — Week 3 Day 5 (`kpi_framework.md`)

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
Across the 2025–2026 operating window, total booked revenue reached **₹53,259,824.57** with an Average Order Value (AOV) of **₹106,519.65** and a blended Gross Margin of **32.5%**. Year-over-Year revenue expanded by **+22.1%** in 2026 compared to 2025, led by **Technology** (`Technology`) as the primary revenue driver and **North / South** regions contributing the largest share of enterprise volume.

### Complication (Trends & Anomalies Detected)
1. **Mid-Quarter Volatility & Discount Compression:** Monthly revenue exhibits sharp end-of-quarter surges followed by 18–22% post-quarter dips, while heavy quarter-end discounting in **Furniture** compressed gross margins below the `32.0%` target threshold.
2. **Regional Concentration Risk:** Over half of total revenue is concentrated in the top two regions, whereas **East** region order velocity lags behind target despite comparable average ticket sizes.

### Resolution (Recommended Actions)
1. **Enforce Margin Guardrails (`Leading Fix`):** Require VP approval for discounts exceeding `12%` on Furniture & Office Supplies to restore blended Gross Margin above `33.0%`.
2. **Rebalance Regional Pipeline Coverage:** Increase SDR outbound quota in the **East** region to maintain `>= 3.2x` qualified pipeline coverage by Week 4 of each quarter, smoothing month-1 revenue dips.
