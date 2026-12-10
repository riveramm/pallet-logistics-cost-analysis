-- 6. Empty mile % by lane
SELECT Lane,
       SUM(Empty_Miles) AS Empty_Miles,
       100.0 * SUM(Empty_Miles) / (SUM(Miles) + SUM(Empty_Miles)) AS Empty_Mile_Pct
FROM Loads
GROUP BY Lane
ORDER BY Empty_Mile_Pct DESC;
