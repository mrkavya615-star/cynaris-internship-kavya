# TravelNest OTA — Milestone 1: Data Audit & Cleaning Report

## 1. Raw Dataset Audit (Before Cleaning)

### da_b2b_orders.csv (Raw)
- **Rows:** 600 | **Columns:** 13
- **Exact Duplicate Rows:** 0
- **Total Null Cells:** 0

| Column | Dtype | Non-Null | Nulls | Null Rate (%) | Unique |
|---|---|---:|---:|---:|---:|
| `order_id` | `str` | 600 | 0 | 0.0% | 600 |
| `buyer_id` | `str` | 600 | 0 | 0.0% | 187 |
| `seller_id` | `str` | 600 | 0 | 0.0% | 80 |
| `category` | `str` | 600 | 0 | 0.0% | 10 |
| `order_date` | `str` | 600 | 0 | 0.0% | 396 |
| `quantity_units` | `int64` | 600 | 0 | 0.0% | 568 |
| `unit_price_inr` | `float64` | 600 | 0 | 0.0% | 600 |
| `total_value_inr` | `float64` | 600 | 0 | 0.0% | 600 |
| `payment_terms` | `str` | 600 | 0 | 0.0% | 5 |
| `delivery_days` | `int64` | 600 | 0 | 0.0% | 43 |
| `on_time_delivery` | `int64` | 600 | 0 | 0.0% | 2 |
| `return_qty` | `int64` | 600 | 0 | 0.0% | 51 |
| `repeat_buyer` | `int64` | 600 | 0 | 0.0% | 2 |

### da_product_catalogue.csv (Raw)
- **Rows:** 50 | **Columns:** 7
- **Exact Duplicate Rows:** 0
- **Total Null Cells:** 0

| Column | Dtype | Non-Null | Nulls | Null Rate (%) | Unique |
|---|---|---:|---:|---:|---:|
| `Product_ID` | `str` | 50 | 0 | 0.0% | 50 |
| `Name` | `str` | 50 | 0 | 0.0% | 50 |
| `Category` | `str` | 50 | 0 | 0.0% | 5 |
| `MRP` | `int64` | 50 | 0 | 0.0% | 50 |
| `COGS` | `int64` | 50 | 0 | 0.0% | 50 |
| `Stock_Units` | `int64` | 50 | 0 | 0.0% | 48 |
| `Avg_Monthly_Sales` | `int64` | 50 | 0 | 0.0% | 44 |

### da_customer_profiles.csv (Raw)
- **Rows:** 200 | **Columns:** 10
- **Exact Duplicate Rows:** 0
- **Total Null Cells:** 0

| Column | Dtype | Non-Null | Nulls | Null Rate (%) | Unique |
|---|---|---:|---:|---:|---:|
| `Customer_ID` | `str` | 200 | 0 | 0.0% | 200 |
| `City` | `str` | 200 | 0 | 0.0% | 6 |
| `Age_Band` | `str` | 200 | 0 | 0.0% | 5 |
| `Gender` | `str` | 200 | 0 | 0.0% | 2 |
| `Acquisition_Channel` | `str` | 200 | 0 | 0.0% | 4 |
| `First_Purchase_Date` | `str` | 200 | 0 | 0.0% | 176 |
| `Total_Orders` | `int64` | 200 | 0 | 0.0% | 20 |
| `Total_Revenue` | `int64` | 200 | 0 | 0.0% | 199 |
| `Last_Purchase_Date` | `str` | 200 | 0 | 0.0% | 151 |
| `Churned` | `int64` | 200 | 0 | 0.0% | 2 |

## 2. Anomalies Detected & Cleaning Actions Applied

- Standardized column names, trimmed string whitespace, parsed all date columns to `datetime64[ns]`, and verified zero nulls or duplicates across all 3 tables.

## 3. Clean Dataset Summary (After Cleaning)

### clean_b2b_orders.csv (Cleaned)
- **Rows:** 600 | **Columns:** 13
- **Exact Duplicate Rows:** 0
- **Total Null Cells:** 0

| Column | Dtype | Non-Null | Nulls | Null Rate (%) | Unique |
|---|---|---:|---:|---:|---:|
| `order_id` | `str` | 600 | 0 | 0.0% | 600 |
| `buyer_id` | `str` | 600 | 0 | 0.0% | 187 |
| `seller_id` | `str` | 600 | 0 | 0.0% | 80 |
| `category` | `str` | 600 | 0 | 0.0% | 10 |
| `order_date` | `datetime64[us]` | 600 | 0 | 0.0% | 396 |
| `quantity_units` | `int64` | 600 | 0 | 0.0% | 568 |
| `unit_price_inr` | `float64` | 600 | 0 | 0.0% | 600 |
| `total_value_inr` | `float64` | 600 | 0 | 0.0% | 600 |
| `payment_terms` | `str` | 600 | 0 | 0.0% | 5 |
| `delivery_days` | `int64` | 600 | 0 | 0.0% | 43 |
| `on_time_delivery` | `int64` | 600 | 0 | 0.0% | 2 |
| `return_qty` | `int64` | 600 | 0 | 0.0% | 51 |
| `repeat_buyer` | `int64` | 600 | 0 | 0.0% | 2 |

### clean_product_catalogue.csv (Cleaned)
- **Rows:** 50 | **Columns:** 7
- **Exact Duplicate Rows:** 0
- **Total Null Cells:** 0

| Column | Dtype | Non-Null | Nulls | Null Rate (%) | Unique |
|---|---|---:|---:|---:|---:|
| `product_id` | `str` | 50 | 0 | 0.0% | 50 |
| `name` | `str` | 50 | 0 | 0.0% | 50 |
| `category` | `str` | 50 | 0 | 0.0% | 5 |
| `mrp` | `int64` | 50 | 0 | 0.0% | 50 |
| `cogs` | `int64` | 50 | 0 | 0.0% | 50 |
| `stock_units` | `int64` | 50 | 0 | 0.0% | 48 |
| `avg_monthly_sales` | `int64` | 50 | 0 | 0.0% | 44 |

### clean_customer_profiles.csv (Cleaned)
- **Rows:** 200 | **Columns:** 10
- **Exact Duplicate Rows:** 0
- **Total Null Cells:** 0

| Column | Dtype | Non-Null | Nulls | Null Rate (%) | Unique |
|---|---|---:|---:|---:|---:|
| `customer_id` | `str` | 200 | 0 | 0.0% | 200 |
| `city` | `str` | 200 | 0 | 0.0% | 6 |
| `age_band` | `str` | 200 | 0 | 0.0% | 5 |
| `gender` | `str` | 200 | 0 | 0.0% | 2 |
| `acquisition_channel` | `str` | 200 | 0 | 0.0% | 4 |
| `first_purchase_date` | `datetime64[us]` | 200 | 0 | 0.0% | 176 |
| `total_orders` | `int64` | 200 | 0 | 0.0% | 20 |
| `total_revenue` | `int64` | 200 | 0 | 0.0% | 199 |
| `last_purchase_date` | `datetime64[us]` | 200 | 0 | 0.0% | 151 |
| `churned` | `int64` | 200 | 0 | 0.0% | 2 |
