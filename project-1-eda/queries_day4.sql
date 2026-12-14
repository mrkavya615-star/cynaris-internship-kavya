-- ==========================================================
-- Week 1, Day 4: SQL Subqueries & CTEs
-- Deliverable: queries_day4.sql
-- ==========================================================

-- 1. Create and Populate Sample Sales Reps Table
CREATE TABLE sales_reps (
    rep_id      INTEGER PRIMARY KEY,
    rep_name    TEXT,
    region      TEXT,
    sales_amt   REAL,
    target_amt  REAL
);

INSERT INTO sales_reps VALUES
    (1, 'Aarav',   'North', 120000, 100000),
    (2, 'Bhavna',  'North',  85000,  90000),
    (3, 'Charan',  'South', 150000, 120000),
    (4, 'Divya',   'South', 110000, 100000),
    (5, 'Eshan',   'East',   95000,  80000),
    (6, 'Farah',   'East',   70000,  75000),
    (7, 'Gaurav',  'West',  140000, 110000),
    (8, 'Hema',    'West',  105000, 100000);

-- 2. Practical Task 1: Non-Correlated Subquery to Find Above-Average Sales
-- The inner query runs once to calculate the overall average sales across all reps.
SELECT rep_id, rep_name, region, sales_amt
FROM sales_reps
WHERE sales_amt > (
    SELECT AVG(sales_amt)
    FROM sales_reps
);

-- 3. Practical Task 2: Correlated Subquery to Find the Top Performer per Region
-- The inner query references the outer table (s1.region) to find each region's highest sale.
SELECT s1.region, s1.rep_name, s1.sales_amt
FROM sales_reps AS s1
WHERE s1.sales_amt = (
    SELECT MAX(s2.sales_amt)
    FROM sales_reps AS s2
    WHERE s2.region = s1.region
);

-- 4. Practical Task 3: Rewrite a Nested Subquery as a CTE Using the WITH Clause
-- Finds reps in regions whose total regional sales exceed 200,000.
WITH high_performing_regions AS (
    SELECT region, SUM(sales_amt) AS region_total
    FROM sales_reps
    GROUP BY region
    HAVING SUM(sales_amt) > 200000
)
SELECT r.rep_name, r.region, r.sales_amt, h.region_total
FROM sales_reps AS r
INNER JOIN high_performing_regions AS h
    ON r.region = h.region;

-- 5. Practical Task 4: Chain 2 CTEs in a Single Query
-- CTE 1 calculates regional averages; CTE 2 flags reps who beat both their regional average and target.
WITH regional_avg AS (
    SELECT region, AVG(sales_amt) AS avg_region_sales
    FROM sales_reps
    GROUP BY region
),
star_performers AS (
    SELECT s.rep_id,
           s.rep_name,
           s.region,
           s.sales_amt,
           ROUND(ra.avg_region_sales, 2) AS avg_region_sales
    FROM sales_reps AS s
    INNER JOIN regional_avg AS ra
        ON s.region = ra.region
    WHERE s.sales_amt > ra.avg_region_sales
      AND s.sales_amt >= s.target_amt
)
SELECT *
FROM star_performers
ORDER BY sales_amt DESC;