CREATE TABLE dbo.DimDate (
    DateKey INT PRIMARY KEY,
    FullDate DATE NOT NULL,
    MonthName NVARCHAR(20),
    Quarter INT,
    Year INT
);

CREATE TABLE dbo.DimProduct (
    ProductKey INT IDENTITY(1,1) PRIMARY KEY,
    Category NVARCHAR(50),
    Product NVARCHAR(100)
);

CREATE TABLE dbo.FactSales (
    OrderID NVARCHAR(20) PRIMARY KEY,
    DateKey INT REFERENCES dbo.DimDate(DateKey),
    ProductKey INT REFERENCES dbo.DimProduct(ProductKey),
    City NVARCHAR(50),
    Channel NVARCHAR(30),
    Quantity INT,
    UnitPrice DECIMAL(12,2),
    DiscountPct DECIMAL(5,2),
    NetAmount DECIMAL(14,2)
);
