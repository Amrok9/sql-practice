# SQL Practice

My SQL problem solutions: SQL queries run from Python on SQLite databases, with the results shown as tables and charts.

## Exercises

| # | Exercise | SQL concepts | Notebook |
|---|----------|--------------|----------|
| 01 | University database (students, courses, grades) | `SELECT`, `WHERE`, `ORDER BY`, `GROUP BY`, `COUNT`, `MIN`, subqueries, `JOIN`, `DISTINCT`, `NOT IN`, `HAVING`, `CASE` | [Open](exercises/SQL_Exercise.ipynb) · [Run in Colab](https://colab.research.google.com/github/Amrok9/sql-practice/blob/main/exercises/SQL_Exercise.ipynb) |
| 02 | Sales data analysis (Northwind database) | Multi-table `JOIN`s, `SUM` / `AVG` / `MIN` / `MAX`, date grouping with `strftime`, parameterized queries, CTEs (`WITH`), cohort analysis, pandas `pivot_table`, matplotlib charts | [Open](exercises/SQL_Data_Analysis_Excercise.ipynb) · [Run in Colab](https://colab.research.google.com/github/Amrok9/sql-practice/blob/main/exercises/SQL_Data_Analysis_Excercise.ipynb) |

### 01 – University database

Three tables, `Student`, `Course`, and `Grade_Report`, and 10 questions that build up from simple filters to harder ones:

1. Print and verify all tables
2. Count students in each class
3. Courses with more than 3 credit hours
4. Students in a specific major (parameterized query)
5. Courses sorted by credit hours
6. Number of courses in each department
7. Courses with the lowest credit hours (handles ties)
8. Students with at least one A
9. Students with no A grades
10. Straight-A students

### 02 – Sales data analysis (Northwind)

Business questions answered on the Northwind sample database (customers, employees, orders, and order lines), using sales = `UnitPrice × Quantity × (1 − Discount)`:

1. Number of orders per customer
2. Average freight cost by ship country
3. Total sales per employee
4. Monthly sales trend for one country
5. Customer lifetime value (first order, last order, total sales)
6. Average order value by customer country (two-step aggregation with a CTE)
7. Total sales and average discount per employee
8. Year-over-year sales trend
9. Customer cohorts by first-order year
10. Sales heatmap by year and country

## Repository structure

```
sql-practice/
└── exercises/
    ├── SQL_Exercise.ipynb                  ← 01 University database
    └── SQL_Data_Analysis_Excercise.ipynb   ← 02 Northwind sales analysis
```

## How to run

**In the browser:** click **Run in Colab** next to a notebook, then choose **Runtime → Run all**.

**On your computer:** you need Python 3 with `pandas`, `matplotlib`, and Jupyter (`sqlite3` is built into Python). Run the cells from top to bottom.
- Exercise 01 builds its own small database in its first cell.
- Exercise 02 downloads the Northwind database in its first cell with `wget`, which works in Colab and on Linux/macOS. On Windows, download the file once and save it as `northwind.sqlite` next to the notebook.

## Tools

Python · SQLite (`sqlite3`) · pandas · matplotlib · Jupyter
