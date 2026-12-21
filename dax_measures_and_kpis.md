# Power BI Star Schema, RLS & DAX Measures Reference (Project 1 — Week 3)

## 1. Star Schema & Row-Level Security (Day 1)
- **Fact Table:** `fact_sales` (`order_id`, `order_date`, `region`, `category`, `product`, `quantity`, `unit_price`, `revenue`)
- **Dimensions:** `dim_date` (1:Many on `order_date`), `dim_region_rls` (1:Many on `region`)
- **Row-Level Security (RLS) Role `Region Manager`:** `[Region] = USERPRINCIPALNAME()` / `[Region] = "South"`
- **Bookmarks & Tooltips:** Bookmarks configured for `YTD View` vs. `MTD View` toggle; custom tooltip page `Product_Detail_Tooltip` shows unit price, quantity, and margin on hover.

## 2. Core & Time-Intelligence DAX Measures (Day 2)
```dax
Total Revenue = SUM(fact_sales[revenue])
Avg Order Value = AVERAGE(fact_sales[revenue])
Revenue YTD = TOTALYTD([Total Revenue], dim_date[order_date])
Revenue SPLY = CALCULATE([Total Revenue], SAMEPERIODLASTYEAR(dim_date[order_date]))
YoY Growth % = DIVIDE([Revenue YTD] - [Revenue SPLY], [Revenue SPLY], 0)
MoM Growth % = DIVIDE([Total Revenue] - CALCULATE([Total Revenue], DATEADD(dim_date[order_date], -1, MONTH)), CALCULATE([Total Revenue], DATEADD(dim_date[order_date], -1, MONTH)), 0)
Revenue QTD = TOTALQTD([Total Revenue], dim_date[order_date])
Revenue MTD = TOTALMTD([Total Revenue], dim_date[order_date])
Top Product = CALCULATE(SELECTEDVALUE(fact_sales[product]), TOPN(1, VALUES(fact_sales[product]), [Total Revenue], DESC))
```
- **Observed Results:** Total Revenue = **₹72,194,565.76** | 2026 YTD = **₹36,563,264.93** | YoY Growth = **2.62%** | Top Product = **4K Monitor Ultra**
