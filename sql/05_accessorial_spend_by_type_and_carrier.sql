-- 5. Accessorial spend by type and carrier
SELECT Carrier, Accessorial_Type,
       COUNT(*) AS Times_Charged,
       SUM(Accessorials) AS Total_Spend
FROM Loads
WHERE Accessorials > 0
GROUP BY Carrier, Accessorial_Type
ORDER BY Total_Spend DESC;
