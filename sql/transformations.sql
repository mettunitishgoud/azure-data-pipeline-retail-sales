-- Duplicate check
SELECT OrderID, COUNT(*) AS DuplicateCount
FROM staging.RawSales
GROUP BY OrderID
HAVING COUNT(*) > 1;

-- Clean Silver layer
SELECT DISTINCT
    OrderID,
    CAST(OrderDate AS DATE) AS OrderDate,
    TRIM(City) AS City,
    TRIM(Category) AS Category,
    TRIM(Product) AS Product,
    Quantity,
    UnitPrice,
    DiscountPct,
    NetAmount,
    Channel
INTO silver.Sales
FROM staging.RawSales
WHERE OrderID IS NOT NULL
  AND NetAmount >= 0
  AND DiscountPct BETWEEN 0 AND 100;

-- Monthly sales for Power BI
SELECT
    FORMAT(OrderDate, 'yyyy-MM') AS SalesMonth,
    Category,
    Channel,
    SUM(NetAmount) AS TotalSales,
    COUNT(*) AS Orders
FROM silver.Sales
GROUP BY FORMAT(OrderDate, 'yyyy-MM'), Category, Channel
ORDER BY SalesMonth, TotalSales DESC;
