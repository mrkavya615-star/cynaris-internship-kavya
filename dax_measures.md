# DAX Basics & KPI Scorecards — Week 3 Day 2 (`dax_measures.md`)

## Part A: 5 Core DAX Expressions & Explanations (Practical Tasks)

### 1. Filtered Measure using `CALCULATE()`
```dax
Technology Revenue =
CALCULATE(
    SUM(Sales[Revenue]),
    Sales[Category] = "Technology"
)
```
- **Explanation:** `CALCULATE()` modifies the active filter context so `SUM(Sales[Revenue])` evaluates strictly for rows where `Sales[Category] = "Technology"` (**Observed Value:** `₹24,333,711.05`).

### 2. Year-to-Date (YTD) Sales Measure using `DATESYTD()`
```dax
YTD Sales =
CALCULATE(
    SUM(Sales[Revenue]),
    DATESYTD(DimDate[OrderDate])
)
```
- **Explanation:** `DATESYTD()` returns a single-column table of dates from January 1 of the current filter year up to the latest date in the filter context (**Observed 2026 YTD:** `₹33,270,715.83`).

### 3. Running Total Measure using `EARLIER()`
```dax
Running Total Revenue =
CALCULATE(
    SUM(Sales[Revenue]),
    FILTER(
        ALL(Sales),
        Sales[OrderDate] <= EARLIER(Sales[OrderDate])
    )
)
```
- **Explanation:** `EARLIER()` accesses the outer row context's `OrderDate` inside a nested row scan (`FILTER(ALL(Sales), ...)`), summing all orders up to and including the current row's date (**Final Cumulative Total:** `₹57,267,193.04`).

### 4. Calculated Column for `Profit Margin %`
```dax
Profit Margin % =
DIVIDE(
    Sales[Revenue] - Sales[Cost],
    Sales[Revenue],
    0
) * 100
```
- **Explanation:** Evaluated row-by-row at data refresh time using row context and stored in the model (**Average Order Margin:** `32.40%`).

### 5. Context Transition: Row Context vs. Filter Context
- **Row Context:** Exists automatically inside calculated columns and iterator functions (`SUMX`, `FILTER`, `AVERAGEX`). It knows *which single row* is currently being evaluated, but does **not** filter related tables on its own.
- **Filter Context:** Created by report visuals, slicers, page filters, and `CALCULATE()` filter arguments. It restricts the set of rows visible before an aggregation runs.
- **Context Transition:** Wrapping an expression in `CALCULATE()` inside a row context converts every column value of the current row into an equivalent filter context—allowing measures to evaluate per row dynamically.

---

## Part B: Today's Project Task — KPI Scorecard DAX Measures

```dax
Total Revenue = SUM(Sales[Revenue])

CY Revenue = TOTALYTD([Total Revenue], DimDate[OrderDate])
PY Revenue = CALCULATE([Total Revenue], SAMEPERIODLASTYEAR(DimDate[OrderDate]))
YoY Growth % = DIVIDE([CY Revenue] - [PY Revenue], [PY Revenue], 0)

Prev Month Revenue = CALCULATE([Total Revenue], DATEADD(DimDate[OrderDate], -1, MONTH))
MoM Growth % = DIVIDE([Total Revenue] - [Prev Month Revenue], [Prev Month Revenue], 0)

Top Product =
CALCULATE(
    SELECTEDVALUE(Sales[Product]),
    TOPN(1, VALUES(Sales[Product]), [Total Revenue], DESC)
)

Avg Order Value = AVERAGE(Sales[Revenue])
```

| KPI Measure | Computed Result (2025–2026 Dataset) |
| :--- | :--- |
| **Total Revenue** | `₹57,267,193.04` |
| **YoY Growth % (2026 vs 2025)** | `38.65%` |
| **MoM Growth % (Dec vs Nov 2026)** | `-13.85%` |
| **Top Product (`TOPN`)** | `Enterprise Laptop Pro` (`₹8,992,316.78`) |
| **Average Order Value (AOV)** | `₹114,534.39` |
