import pandas as pd

file_path = r"data/AdventureWorks2019Export.xls"

product = pd.read_excel(file_path, sheet_name="Product")
transaction = pd.read_excel(file_path, sheet_name="TransactionHistory")
workorder = pd.read_excel(file_path, sheet_name="WorkOrder")

product_ids = set(product["ProductID"])

transaction_matches = (
    transaction["ProductID"]
    .isin(product_ids)
    .sum()
)

workorder_matches = (
    workorder["ProductID"]
    .isin(product_ids)
    .sum()
)

print("Transaction matches:")
print(transaction_matches)
print("Total Transaction rows:")
print(len(transaction))

print()

print("WorkOrder matches:")
print(workorder_matches)
print("Total WorkOrder rows:")
print(len(workorder))