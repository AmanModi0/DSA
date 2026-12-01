SELECT * , CASE 
            WHEN ABS(x + y) > ABS(z) AND ABS(x + z) > ABS(y) AND ABS(z + y) > ABS(x) THEN "Yes" 
            ELSE "No" 
           END AS triangle
FROM Triangle