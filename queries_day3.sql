CREATE TABLE sales (
    sale_id   INTEGER PRIMARY KEY,
    region    TEXT,
    category  TEXT,
    sale_date TEXT,
    quantity  INTEGER,
    revenue   REAL
);

INSERT INTO sales VALUES
    (1, 'North', 'Electronics', '2026-01-10', 2, 60000),
    (2, 'North', 'Furniture',   '2026-01-18', 1, 15000),
    (3, 'South', 'Electronics', '2026-01-25', 3, 90000),
    (4, 'South', 'Clothing',    '2026-02-05', 5, 12500),
    (5, 'East',  'Electronics', '2026-02-14', 1, 32000),
    (6, 'East',  'Furniture',   '2026-02-22', 4, 48000),
    (7, 'West',  'Clothing',    '2026-03-03', 6, 18000),
    (8, 'West',  'Electronics', '2026-03-19', 2, 70000);

SELECT region, COUNT(*) AS total_orders
FROM sales
GROUP BY region;

SELECT region, SUM(revenue) AS total_revenue
FROM sales
GROUP BY region;

SELECT category, AVG(revenue) AS avg_order_revenue
FROM sales
GROUP BY category;

SELECT category, MAX(revenue) AS highest_order_revenue
FROM sales
GROUP BY category;

SELECT category, MIN(revenue) AS lowest_order_revenue
FROM sales
GROUP BY category;

SELECT region, category, SUM(quantity) AS total_units, SUM(revenue) AS total_revenue
FROM sales
GROUP BY region, category;

SELECT SUBSTR(sale_date, 1, 7) AS sale_month,
       COUNT(sale_id) AS monthly_orders,
       SUM(revenue) AS monthly_revenue
FROM sales
GROUP BY SUBSTR(sale_date, 1, 7);

SELECT category,
       COUNT(*) AS order_count,
       SUM(revenue) AS total_revenue,
       AVG(revenue) AS avg_revenue
FROM sales
GROUP BY category
HAVING SUM(revenue) > 50000;

SELECT sale_id,
       region,
       category,
       sale_date,
       revenue,
       SUM(revenue) OVER (PARTITION BY category) AS category_total_revenue,
       SUM(revenue) OVER (ORDER BY sale_date, sale_id) AS running_total_revenue
FROM sales;