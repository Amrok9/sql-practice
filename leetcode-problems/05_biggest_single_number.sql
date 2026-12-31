-- 619. Biggest Single Number
-- https://leetcode.com/problems/biggest-single-number/
-- Inner query finds numbers that appear once; MAX picks the biggest and returns NULL if there are none

SELECT MAX(num) AS num
FROM (
    SELECT num
    FROM MyNumbers
    GROUP BY num
    HAVING COUNT(*) = 1
) AS singles;
