WITH requests(stage, minutes, err) AS (
 VALUES ('A',20,0),('A',40,1),('A',60,0),
        ('B',10,0),('B',15,0),('B',35,0)
)
SELECT stage, COUNT(*) AS n, ROUND(AVG(minutes),1) AS lead_min,
 ROUND(100.0*AVG(minutes<=30),1) AS sla_pct,
 ROUND(100.0*AVG(err),1) AS error_pct
FROM requests GROUP BY stage ORDER BY stage;
