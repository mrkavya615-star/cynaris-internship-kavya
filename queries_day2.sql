CREATE TABLE departments(
    dept_id INTEGER PRIMARY KEY,
    dept_name TEXT
);
INSERT INTO departments VALUES(10,'Data Analytics'),(20,'Engineering'),(30,'Marketing');
INSERT INTO employees VALUES(1,'Kiran',10,NULL,75000),
(2,'Rohan',10,1,62000),(3,'Ananya',20,1,80000),(4,'Vikram',NULL,3,55000);
SELECT e.emp_id,e.emp_name,d.dept_name,e.salary
FROM employees AS e
INNER JOIN departments AS d
    ON e.dept_id=dept_id;
SELECT e.emp_id,e.emp_name,d.dept_name
FROM employees AS e
LEFT JOIN departments AS d 
    ON e.dept_id=dept_id;
SELECT e.emp_name,d.dept_id,d.dept_name
FROM employees AS e 
RIGHT JOIN departments AS d 
    ON e.dept_id=d.dept_id;
SELECT e.emp_name,d.dept_name
FROM employees AS e 
FULL OUTER JOIN departments AS d 
    ON e.dept_id=d.dept_id;
SELECT e.emp_name AS employee, m.emp_name AS manager
FROM employees AS e 
INNER JOIN employees AS m 
    ON e.manager_id=m.emp_id;
SELECT DISTINCT d.dept_id,d.dept_name
FROM departments AS d 
INNER JOIN employees AS e 
    ON d.dept_id=e.dept_id;