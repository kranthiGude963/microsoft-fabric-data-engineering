
import pandas as pd

# Fictional sample order data
orders = {
    "OrderID": ["ORD1001", "ORD1002", "ORD1003", "ORD1003"],
    "CustomerID": ["CUS001", "CUS002", "CUS003", "CUS003"],
    "OrderAmount": [1500.00, 2500.00, 3200.00, 3200.00]
}

df = pd.DataFrame(orders)

# Check missing values
print("Missing values:")
print(df.isnull().sum())

# Check duplicate order IDs
duplicates = df[df.duplicated(subset=["OrderID"], keep=False)]

print("\nDuplicate orders:")
print(duplicates)

# Check invalid order amounts
invalid_amounts = df[df["OrderAmount"] <= 0]

print("\nInvalid amounts:")
print(invalid_amounts)

# Summary
print("\nTotal records:", len(df))
print("Unique orders:", df["OrderID"].nunique())
print("Total order value:", df["OrderAmount"].sum())
