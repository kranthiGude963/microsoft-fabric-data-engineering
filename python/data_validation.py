

import pandas as pd
from pathlib import Path

# Load fictional sample data
file_path = (
    Path(__file__).resolve().parent.parent
    / "sample-data"
    / "sample_orders.csv"
)

df = pd.read_csv(file_path)

print("GLOBAL ORDER DATA VALIDATION")
print("-" * 40)

# 1. Total records
print("Total records:", len(df))

# 2. Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# 3. Check duplicate order IDs
duplicates = df[df.duplicated("OrderID", keep=False)]

print("\nDuplicate order records:")
print(duplicates)

# 4. Validate quantities
invalid_quantity = df[df["Quantity"] <= 0]

print("\nInvalid quantities:")
print(invalid_quantity)

# 5. Calculate order value
df["OrderValue"] = df["Quantity"] * df["UnitPrice"]

print("\nOrder value by source system:")
print(
    df.groupby("SourceSystem")["OrderValue"]
    .sum()
)

# 6. Overall order value
print("\nTotal order value:", df["OrderValue"].sum())

# 7. Unique order count
print("Unique orders:", df["OrderID"].nunique())

