-- 1890. The Latest Login in 2020
-- https://leetcode.com/problems/the-latest-login-in-2020/
-- Keep only 2020 logins, then MAX(time_stamp) per user gives the latest one

SELECT user_id, MAX(time_stamp) AS last_stamp
FROM Logins
WHERE time_stamp >= '2020-01-01'
  AND time_stamp <  '2021-01-01'
GROUP BY user_id;
