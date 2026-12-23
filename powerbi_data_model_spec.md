# Power BI Fundamentals & Star Schema Report Specification (Week 3 — Day 1)

## 1. Star Schema Data Model (`clean_data.csv` -> Fact & Dimensions)
- **Fact Table (`fact_sales.csv`):** `400` rows (`order_id`, `date_key`, `region_id`, `product_id`, `quantity`, `unit_price`, `revenue`)
- **Date Dimension (`dim_date.csv`):** `234` unique dates (`date_key`, `order_date`, `year`, `quarter`, `month_num`, `month_name`, `day_of_week`) — **1:Many** on `date_key`
- **Region Dimension (`dim_region.csv`):** `4` regions (`region_id`, `region`, `zone_lead`) — **1:Many** on `region_id`
- **Product Dimension (`dim_product.csv`):** `9` products (`product_id`, `product`, `category`) — **1:Many** on `product_id`

## 2. Three Report Pages & Interactive Slicers
1. **Page 1 — Executive Overview:** KPI cards (`Total Revenue = ₹40,409,349.60`, `Orders = 400`, `AOV = ₹101,023.37`) + Monthly Revenue Trendline.
2. **Page 2 — Regional & Category Drill-Down:** Clustered Bar Chart (`Region × Category`) with hierarchical drill-down (`Region -> Category -> Product`).
3. **Page 3 — KPI Summary & Product Performance:** Ranked horizontal bar chart of top-performing products and summary matrix.
- **Global Synced Slicers:** `Date Range` (`dim_date[order_date]`), `Region` (`dim_region[region]`), and `Category` (`dim_product[category]`).

## 3. Power BI Desktop & Service Publish Checklist
- Import `fact_sales.csv`, `dim_date.csv`, `dim_region.csv`, and `dim_product.csv` into Power BI Desktop (`Get Data -> Text/CSV`).
- Verify `1:*` single-direction relationships in **Model View**, save as `powerbi_w3d1_sales_report.pbix`, and publish to **My Workspace** on Power BI Service (`Publish to web / View-only link`).
