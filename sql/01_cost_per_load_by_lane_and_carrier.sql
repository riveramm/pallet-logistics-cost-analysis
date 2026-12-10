-- 1. Cost per load by lane and carrier
SELECT Lane, Carrier,
       COUNT(*) AS Total_Loads,
       SUM(Linehaul + Fuel + Accessorials) / COUNT(*) AS Cost_Per_Load
FROM Loads
GROUP BY Lane, Carrier
ORDER BY Cost_Per_Load DESC;
