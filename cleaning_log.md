# Data Cleaning & Quality Log — Week 2 Day 4

## 1. Before vs. After Data Quality Comparison

| Quality Metric | Before Cleaning | After Cleaning | Action Taken |
| :--- | :---: | :---: | :--- |
| **Row Count** | 10 | 9 | Removed 1 exact duplicate row (`Order ID 102`) |
| **Column Count** | 7 | 7 | Normalised headers to `snake_case` |
| **Total Missing Values** | 7 | 0 | Median, Mode, and Forward-Fill (`ffill`) imputation |
| **Duplicate Rows** | 1 | 0 | Applied `.drop_duplicates()` |
| **String Formatting** | Mixed case & whitespace | Standardised Title Case | Applied `.str.strip().str.title()` |
| **Date Column Type** | `object` (string) | `datetime64[ns]` | Converted `order_date` via `pd.to_datetime()` |
| **Price Outliers (`unit_price`)** | 1 (`$9,500.00`) | 0 (Capped at `$1,182.50`) | Capped using 1.5x IQR bounds `(0.0, np.float64(1182.5))` |

## 2. Column-Level Imputation & Transformation Decisions
- **`units_sold` & `unit_price`:** Imputed missing values using **median** to prevent skew from extreme price outliers.
- **`customer_region` & `category`:** Standardised casing/whitespace first so identical categories merged properly, then imputed missing values using **mode**.
- **`daily_sensor_temp`:** Imputed sequential missing readings using **forward-fill (`ffill`)** appropriate for time-series continuity.
- **`unit_price` Outliers:** Detected values outside `[Q1 - 1.5*IQR, Q3 + 1.5*IQR]` (`(0.0, np.float64(1182.5))`) and capped the `$9,500.00` anomaly to `$1,182.50`.
