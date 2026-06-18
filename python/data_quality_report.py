import pandas as pd

file_path = r"data/AdventureWorks2019Export.xls"

product = pd.read_excel(file_path, sheet_name="Product")
transaction = pd.read_excel(file_path, sheet_name="TransactionHistory")
workorder = pd.read_excel(file_path, sheet_name="WorkOrder")

print("\nPRODUCT")
print("Rows:", len(product))
print("Nulls:", product.isnull().sum().sum())
print("Duplicates:", product.duplicated().sum())

print("\nTRANSACTION")
print("Rows:", len(transaction))
print("Nulls:", transaction.isnull().sum().sum())
print("Duplicates:", transaction.duplicated().sum())

print("\nWORKORDER")
print("Rows:", len(workorder))
print("Nulls:", workorder.isnull().sum().sum())
print("Duplicates:", workorder.duplicated().sum())