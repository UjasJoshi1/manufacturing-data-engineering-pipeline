import pandas as pd

file_path = r"data/AdventureWorks2019Export.xls"

product = pd.read_excel(file_path, sheet_name="Product")
transaction = pd.read_excel(file_path, sheet_name="TransactionHistory")
workorder = pd.read_excel(file_path, sheet_name="WorkOrder")

print("\nCHECK 1")
print("Duplicate Product IDs:")
print(product["ProductID"].duplicated().sum())

print("\nCHECK 2")
print("Duplicate Transaction IDs:")
print(transaction["TransactionID"].duplicated().sum())

print("\nCHECK 3")
print("Duplicate WorkOrder IDs:")
print(workorder["WorkOrderID"].duplicated().sum())

print("\nCHECK 4")
invalid_products = (
    ~transaction["ProductID"].isin(product["ProductID"])
).sum()

print("Invalid Product References:")
print(invalid_products)

print("\nCHECK 5")
negative_quantity = (
    transaction["Quantity"] < 0
).sum()

print("Negative Quantities:")
print(negative_quantity)

print("\nCHECK 6")
negative_cost = (
    transaction["ActualCost"] < 0
).sum()

print("Negative Costs:")
print(negative_cost)