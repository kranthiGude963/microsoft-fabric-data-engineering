
-- Global Order and Revenue Data Platform
-- Fictional portfolio demonstration

-- 1. Create standardized order header table

CREATE TABLE OrderHeader (
    OrderID VARCHAR(30) NOT NULL,
    CustomerID VARCHAR(30),
    OrderDate DATE,
    RequestedDate DATE,
    ConfirmationDate DATE,
    SourceSystem VARCHAR(30)
);

-- 2. Create standardized order line table

CREATE TABLE OrderLine (
    OrderLineID INT NOT NULL,
    OrderID VARCHAR(30),
    ProductID VARCHAR(30),
    Quantity DECIMAL(18,2),
    UnitPrice DECIMAL(18,2),
    LineAmount DECIMAL(18,2)
);

-- 3. Calculate order line amount

SELECT
    OrderID,
    ProductID,
    Quantity,
    UnitPrice,
    Quantity * UnitPrice AS CalculatedAmount
FROM OrderLine;

-- 4. Aggregate order value

SELECT
    OrderID,
    SUM(LineAmount) AS TotalOrderValue
FROM OrderLine
GROUP BY OrderID;

-- 5. Calculate monthly revenue from invoice lines

SELECT
    YEAR(InvoiceDate) AS RevenueYear,
    MONTH(InvoiceDate) AS RevenueMonth,
    SUM(LineAmount) AS TotalRevenue
FROM InvoiceReportingView
GROUP BY
    YEAR(InvoiceDate),
    MONTH(InvoiceDate);
