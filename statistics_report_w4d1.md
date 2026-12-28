# Descriptive Statistics & Business KPI Report — Week 4 Day 1 (`W4D1`)

## 1. Core Summary Statistics (`Revenue`, `Quantity`, `Discount`)

| Metric | Mean | Median | Mode | Std Dev | Variance | 25th Pct | 75th Pct | 90th Pct | IQR | Skewness |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Revenue (INR)** | ₹86,357.26 | ₹65,650.12 | ₹2,788.85 | ₹79,777.28 | 6,364,414,469 | ₹29,130.95 | ₹127,981.36 | ₹181,131.09 | ₹98,850.41 | 3.50 |
| **Quantity** | 7.29 | 7.00 | 2 | 4.08 | 16.64 | 4.0 | 11.0 | 13.0 | 7.0 | 0.08 |
| **Discount** | 0.10 | 0.10 | 0.05 | 0.09 | 0.0083 | 0.05 | 0.15 | 0.20 | 0.10 | 1.59 |

## 2. Regional Revenue Comparison

| Region | Orders | Mean Revenue | Median Revenue | Std Dev | IQR |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **East** | 100 | ₹91,454.30 | ₹69,384.24 | ₹82,039.00 | ₹96,910.57 |
| **North** | 145 | ₹84,779.36 | ₹65,044.75 | ₹66,185.05 | ₹103,384.11 |
| **South** | 116 | ₹97,069.82 | ₹75,871.99 | ₹102,956.41 | ₹98,044.96 |
| **West** | 119 | ₹73,554.18 | ₹48,958.52 | ₹64,877.91 | ₹87,988.35 |

## 3. Documented Statistical Anomalies (1.5 × IQR Rule)
1. **Right-Skewed Revenue Tail (`Skewness = 3.50`):** Mean revenue (`₹86,357.26`) exceeds the median (`₹65,650.12`), confirming that median + IQR is more representative of a typical order than mean + SD.
2. **High-Value Enterprise Bulk Outliers (`> ₹276,256.97` IQR Fence):** 5 order(s) exceed the `Q3 + 1.5 × IQR` threshold—led by Order ID `9241` (`₹943,724.56`) and Order ID `9001` (`₹548,677.07`).
3. **Extreme Discount Anomaly (`65%` Discount):** Detected an isolated `0.65` discount transaction well above the `90th percentile` (`0.20`), requiring margin-guardrail review.
