-- 3. Lanes above the company average (subquery)
SELECT Lane, Cost_Per_Load
FROM (
    SELECT Lane, SUM(Linehaul + Fuel + Accessorials) / COUNT(*) AS Cost_Per_Load
    FROM Loads
    GROUP BY Lane
) AS lane_costs
WHERE Cost_Per_Load > (SELECT SUM(Linehaul + Fuel + Accessorials) / COUNT(*) FROM Loads)
ORDER BY Cost_Per_Load DESC;
