-- 577. Employee Bonus
-- https://leetcode.com/problems/employee-bonus/
-- LEFT JOIN keeps employees with no bonus (bonus = NULL); NULL < 1000 is not true, so it needs its own check

SELECT e.name, b.bonus
FROM Employee e
LEFT JOIN Bonus b
    ON e.empId = b.empId
WHERE b.bonus < 1000
   OR b.bonus IS NULL;
