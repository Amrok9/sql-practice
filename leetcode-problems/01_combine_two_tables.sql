-- 175. Combine Two Tables
-- https://leetcode.com/problems/combine-two-tables/
-- LEFT JOIN keeps every person, even without an address (city and state become NULL)

SELECT p.firstName, p.lastName, a.city, a.state
FROM Person p
LEFT JOIN Address a
    ON p.personId = a.personId;
