-- 620. Not Boring Movies
-- https://leetcode.com/problems/not-boring-movies/
-- id % 2 = 1 keeps odd ids; <> 'boring' drops boring movies; highest rating first

SELECT id, movie, description, rating
FROM Cinema
WHERE id % 2 = 1
  AND description <> 'boring'
ORDER BY rating DESC;
