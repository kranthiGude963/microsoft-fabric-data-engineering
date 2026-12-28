
-- Incremental Loading Demonstration
-- Fictional portfolio project

-- Create target table
CREATE TABLE TargetOrders (
    OrderID VARCHAR(30),
    CustomerID VARCHAR(30),
    OrderDate DATE,
    OrderAmount DECIMAL(18,2),
    SourceSystem VARCHAR(30),
    LastModifiedDate DATETIME2
);

-- Insert new records and update changed records
MERGE INTO TargetOrders AS TARGET
USING StagingOrders AS SOURCE
    ON TARGET.OrderID = SOURCE.OrderID

WHEN MATCHED
     AND SOURCE.LastModifiedDate > TARGET.LastModifiedDate
THEN UPDATE SET
    TARGET.CustomerID = SOURCE.CustomerID,
    TARGET.OrderDate = SOURCE.OrderDate,
    TARGET.OrderAmount = SOURCE.OrderAmount,
    TARGET.SourceSystem = SOURCE.SourceSystem,
    TARGET.LastModifiedDate = SOURCE.LastModifiedDate

WHEN NOT MATCHED BY TARGET
THEN INSERT (
    OrderID,
    CustomerID,
    OrderDate,
    OrderAmount,
    SourceSystem,
    LastModifiedDate
)
VALUES (
    SOURCE.OrderID,
    SOURCE.CustomerID,
    SOURCE.OrderDate,
    SOURCE.OrderAmount,
    SOURCE.SourceSystem,
    SOURCE.LastModifiedDate
);
