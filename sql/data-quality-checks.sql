
-- Data Quality Validation Examples

-- 1. Check duplicate order IDs

SELECT
    OrderID,
    COUNT(*) AS RecordCount
FROM OrderHeader
GROUP BY OrderID
HAVING COUNT(*) > 1;

-- 2. Check missing customer IDs

SELECT *
FROM OrderHeader
WHERE CustomerID IS NULL;

-- 3. Check invalid order dates

SELECT *
FROM OrderHeader
WHERE RequestedDate < OrderDate;

-- 4. Check order lines without matching headers

SELECT OL.*
FROM OrderLine OL
LEFT JOIN OrderHeader OH
    ON OL.OrderID = OH.OrderID
WHERE OH.OrderID IS NULL;

-- 5. Check invalid quantities

SELECT *
FROM OrderLine
WHERE Quantity <= 0;
