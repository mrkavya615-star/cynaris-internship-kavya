# Superstore Retail Sales & Profitability — Exploratory Data Analysis (EDA)

## 1. Project Overview

This project performs an end-to-end Exploratory Data Analysis (EDA) on the **Sample Superstore dataset (`9,994` orders across `21` attributes)** using Python (`pandas` and `matplotlib`). The objective is to identify profit leakages, evaluate discount thresholds, compare regional and product performance, and uncover seasonal customer trends.

## 2. Project Structure

- `step1_data_discovery.py` — Initial schema, shape, missing values, and statistical inspection.
- `step2_data_cleaning.py` — Datetime parsing, duplicate checks, and feature engineering (`Shipping Days`, `Profit Margin (%)`), outputting `superstore_cleaned.csv`.
- `step3_business_insights.py` — Overall company KPIs and discount-tier profitability analysis.
- `step4_category_region_eda.py` — Category, sub-category, and regional sales/profit aggregation.
- `step5_visualizations.py` — Generates `chart1_profit_by_subcategory.png` and `chart2_sales_profit_by_region.png`.
- `step6_trends_segments.py` — Yearly/monthly seasonality and customer segment profitability, outputting `chart3_monthly_sales_trend.png`.

## 3. Five Key Business Insights & Recommendations

1. **Discounts Above 20% Trigger Severe Losses:**
   - Orders with `0%–20%` discounts remain consistently profitable, whereas orders with discounts above `20%` generate over **`$135,000` in net losses**.
   - _Recommendation:_ Cap standard promotional discounts at `20%` and require manager approval for deeper markdowns.

2. **Tables, Bookcases, and Supplies Drain Overall Profit:**
   - While **Copiers**, **Phones**, and **Accessories** drive top profits, **Tables**, **Bookcases**, and **Supplies** are net loss-makers despite strong sales volume.
   - _Recommendation:_ Audit supplier costs, shipping expenses, and heavy discounting on Furniture sub-categories (`Tables` and `Bookcases`).

3. **The Central Region Revenue-Profit Trap:**
   - **Central** generates **`$501,240`** in sales (surpassing **South**'s `$391,722`), yet records the lowest profit (**`$39,706`**) and lowest margin (**`7.92%`**) due to an average discount of **`24.0%`** (more than double **West**'s `10.9%`).
   - _Recommendation:_ Align Central region discount policies with West and East benchmarks to recover profit margins.

4. **Strong Year-End Seasonality (Q4 Peak):**
   - Sales and profit climb steadily from September through December, peaking in **November and December**, while **January and February** experience the steepest post-holiday slowdown.
   - _Recommendation:_ Increase inventory stock ahead of Q4 and run targeted retention campaigns during Q1 slow months.

5. **Home Office Segment Delivers the Highest Profit Margin:**
   - **Home Office** leads all segments with a **`14.03%` profit margin** (`$60,299` profit on `$429,653` sales), outperforming **Corporate (`13.03%`)** and **Consumer**.
   - _Recommendation:_ Expand B2B/remote-work bundle promotions targeting Home Office and Corporate buyers.

## 4. Visual Highlights

![Profit by Sub-Category](chart1_profit_by_subcategory.png)
![Sales and Profit by Region](chart2_sales_profit_by_region.png)
![Monthly Sales and Profit Trend](chart3_monthly_sales_trend.png)
