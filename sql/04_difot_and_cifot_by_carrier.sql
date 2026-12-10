-- 4. DIFOT and CIFOT by carrier
SELECT Carrier, Load_Type,
       COUNT(*) AS Loads,
       100.0 * SUM(CASE WHEN On_Time = 'Y' AND In_Full = 'Y' THEN 1 ELSE 0 END) / COUNT(*) AS Pct_In_Full_On_Time
FROM Loads
GROUP BY Carrier, Load_Type
ORDER BY Load_Type, Pct_In_Full_On_Time;
