import pandas as pd

file_path = r"data/AdventureWorks2019Export.xls"

product = pd.read_excel(
    file_path,
    sheet_name="Product"
)

transaction = pd.read_excel(
    file_path,
    sheet_name="TransactionHistory"
)

workorder = pd.read_excel(
    file_path,
    sheet_name="WorkOrder"
)

print("\nPRODUCT")
print(product.shape)

print("\nTRANSACTION")
print(transaction.shape)

print("\nWORKORDER")
print(workorder.shape)

print("\nProduct Duplicate IDs")
print(product["ProductID"].duplicated().sum())

print("\nTransaction Duplicate IDs")
print(transaction["TransactionID"].duplicated().sum())

print("\nWorkOrder Duplicate IDs")
print(workorder["WorkOrderID"].duplicated().sum())