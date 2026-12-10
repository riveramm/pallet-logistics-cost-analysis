-- 7. Monthly cost trend
SELECT Month,
       COUNT(*) AS Loads,
       SUM(Linehaul + Fuel + Accessorials) AS Total_Cost,
       SUM(Linehaul + Fuel + Accessorials) / COUNT(*) AS Cost_Per_Load
FROM Loads
GROUP BY Month
ORDER BY Month;
