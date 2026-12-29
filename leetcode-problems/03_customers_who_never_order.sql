-- 183. Customers Who Never Order
-- https://leetcode.com/problems/customers-who-never-order/
-- LEFT JOIN keeps every customer; customers with no order get NULL in the Orders columns

SELECT c.name AS Customers
FROM Customers c
LEFT JOIN Orders o
    ON c.id = o.customerId
WHERE o.id IS NULL;
