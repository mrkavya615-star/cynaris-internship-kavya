# Data Analyst Intern — Project 1 (Weeks 1–4 End-to-End Analytics Capstone)

## Project Overview
End-to-end data analytics solution covering SQL foundations, Python data cleaning & EDA, Power BI / Excel / Looker Studio executive dashboards, and statistical validation & forecasting.

## Repository Structure & Deliverables
* **Week 1 (`feature/week-1-*`):** SQL querying, joins, aggregations (`GROUP BY`/`HAVING`), CTEs, and window functions.
* **Week 2 (`feature/week-2-*`):** Automated Python cleaning pipeline (`clean_data.csv`), exploratory data analysis, and Great Expectations data governance contract.
* **Week 3 (`project/project1-week3-bi`):** Star schema (`fact_sales.csv`, `dim_date.csv`, `dim_region_rls.csv`), DAX time-intelligence KPIs, Excel What-If discount scenarios (`Week3_Excel_Dashboard_and_Scenarios.xlsx`), and 3-page executive BI dashboard (`week3_executive_kpi_dashboard.png`).
* **Week 4 (`project/project1-week4-stats`):**
  * Descriptive statistics & 95% confidence intervals (`week4_descriptive_stats.csv`, `week4_regional_ci_summary.csv`, `week4_day1_stats_and_ci.png`)
  * Lognormal distribution fit (Shapiro-Wilk p = 1.78e-16) & 3-month revenue forecast (`week4_3month_forecast.csv`, `week4_day2_distributions_and_forecast.png`)
  * OLS linear regression models (`week4_day3_ols_regressions.png`: time trend R² = 0.011, discount impact R² = 0.001)
  * Hypothesis testing suite (`week4_hypothesis_tests_results.csv` & `week4_capstone_statistical_dashboard.png`)

## Setup & Reproduction
```bash
pip install pandas numpy matplotlib seaborn scipy openpyxl
python project1_week4_complete.py
```
