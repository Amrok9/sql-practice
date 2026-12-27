# SQL Practice

My SQL problem solutions, written in Python with SQLite. Every query comes with a plain-English explanation of what it does and why the result looks the way it does.

## Exercises

| # | Exercise | SQL concepts | Notebook |
|---|----------|--------------|----------|
| 01 | University database (students, courses, grades) | `SELECT`, `WHERE`, `ORDER BY`, `GROUP BY`, `COUNT`, `MIN`, subqueries, `JOIN`, `DISTINCT`, `NOT IN`, `HAVING`, `CASE` | [Open](exercises/01-university-database/university_database.ipynb) · [Run in Colab](https://colab.research.google.com/github/Amrok9/sql-practice/blob/main/exercises/01-university-database/university_database.ipynb) |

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

## Repository structure

```
sql-practice/
└── exercises/
    └── 01-university-database/
        └── university_database.ipynb
```

## How to run

**In the browser:** click **Run in Colab** next to a notebook, then choose **Runtime → Run all**.

**On your computer:** you need Python 3 with `pandas` and Jupyter (`sqlite3` is built into Python). Open a notebook and run the cells from top to bottom. The first cell creates the database file it uses.

## Tools

Python · SQLite (`sqlite3`) · pandas · Jupyter
