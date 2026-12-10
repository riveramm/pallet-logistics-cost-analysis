-- 2. Lanes above market rate (join to Lanes)
SELECT l.Lane,
       COUNT(*) AS Total_Loads,
       AVG(l.Linehaul + l.Fuel + l.Accessorials) AS Avg_Cost,
       ln.Market_Rate,
       AVG(l.Linehaul + l.Fuel + l.Accessorials) - ln.Market_Rate AS Variance
FROM Loads l
JOIN Lanes ln ON l.Lane = ln.Lane
GROUP BY l.Lane, ln.Market_Rate
HAVING AVG(l.Linehaul + l.Fuel + l.Accessorials) > ln.Market_Rate
ORDER BY Variance DESC;
