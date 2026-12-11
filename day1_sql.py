import sqlite3
import pandas as pd

conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE sales (
id       INTEGER PRIMARY KEY,
product  TEXT,
region   TEXT,
amount   DECIMAL(10,2),
sale_date DATE,
quantity INTEGER,
discount DECIMAL(4,2)
)
''')

cursor.executemany("INSERT INTO sales VALUES (?,?,?,?,?,?,?)", [
(1,  'Laptop',     'North', 85000, '2026-01-15', 2, 0.05),
(2,  'Phone',      'South', 45000, '2026-02-20', 5, 0.10),
(3,  'Tablet',     'East',  32000, '2026-01-28', 3, 0.00),
(4,  'Laptop',     'West',  85000, '2026-03-10', 1, 0.15),
(5,  'Phone',      'North', 45000, '2026-02-05', 4, 0.05),
(6,  'Headphones', 'South',  8000, '2026-03-15',10, 0.00),
(7,  'Tablet',     'North', 32000, '2026-04-01', 2, 0.08),
(8,  'Laptop',     'East',  85000, '2026-01-20', 3, 0.10),
(9,  'Phone',      'West',  45000, '2026-04-18', 6, 0.00),
(10, 'Headphones', 'East',   8000, '2026-02-28', 8, 0.05),
(11, 'Tablet',     'South', 32000, '2026-03-22', 1, 0.12),
(12, 'Laptop',     'South', 85000, '2026-05-10', 2, None),
])
conn.commit()

q1=pd.read_sql("SELECT*FROM sales;",conn)
print("Query 1:All Sales\n",q1,"\n")
q2=pd.read_sql("SELECT product, region, amount FROM sales;",conn)
print("Query 2: Product,Region,Amount \n",q2,"\n")
q3 = pd.read_sql("SELECT * FROM sales WHERE amount > 40000;", conn)
print("Query 3: Amount > 40000 \n", q3, "\n")
q4 = pd.read_sql("SELECT * FROM sales WHERE region = 'North' AND quantity >= 3;", conn)
print("Query 4: North Region AND Quantity >= 3 \n", q4, "\n")
q5 = pd.read_sql("SELECT * FROM sales WHERE product = 'Laptop' OR product = 'Tablet';", conn)
print(" Query 5: Laptop OR Tablet \n", q5, "\n")
q6 = pd.read_sql("SELECT * FROM sales WHERE NOT region = 'South';", conn)
print("Query 6: NOT South Region \n", q6, "\n")
q7 = pd.read_sql("SELECT * FROM sales WHERE product LIKE '%phone%';", conn)
print("Query 7: Product LIKE '%phone%' \n", q7, "\n")
q8 = pd.read_sql("SELECT * FROM sales WHERE region IN ('North', 'East');", conn)
print("Query 8: Region IN ('North', 'East') \n", q8, "\n")
q9 = pd.read_sql("SELECT * FROM sales WHERE amount BETWEEN 30000 AND 50000;", conn)
print("Query 9: Amount BETWEEN 30000 AND 50000 \n", q9, "\n")
q10 = pd.read_sql("SELECT * FROM sales WHERE discount IS NULL;", conn)
print("Query 10: Discount IS NULL \n", q10, "\n")

q_combined = pd.read_sql(
"SELECT * FROM sales WHERE (region = 'North' OR region = 'East') AND NOT product = 'Headphones';",
    conn
)
print("Combined AND, OR, NOT \n", q_combined, "\n")

q4.to_csv('north_sales.csv',index=False)
print("Exported to north_sales.csv")

conn.close()