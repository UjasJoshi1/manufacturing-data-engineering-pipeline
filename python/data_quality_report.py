import pandas as pd
from datetime import datetime
from sqlalchemy import text

from database import engine

file_path = r"data/AdventureWorks2019Export.xls"

datasets = {
    "Product": pd.read_excel(file_path, sheet_name="Product"),
    "TransactionHistory": pd.read_excel(file_path, sheet_name="TransactionHistory"),
    "WorkOrder": pd.read_excel(file_path, sheet_name="WorkOrder")
}

results = []

for table_name, df in datasets.items():

    row_count = len(df)
    null_count = df.isnull().sum().sum()
    duplicate_count = df.duplicated().sum()

    print(f"\n----- {table_name} -----")
    print("Rows:", row_count)
    print("Nulls:", null_count)
    print("Duplicates:", duplicate_count)

    # Row Count Check
    results.append(
        {
            "RunDate": datetime.now(),
            "TableName": table_name,
            "CheckName": "Row Count",
            "Result": "PASS" if row_count > 0 else "FAIL",
            "Details": f"Rows = {row_count}"
        }
    )

    # Null Check
    results.append(
        {
            "RunDate": datetime.now(),
            "TableName": table_name,
            "CheckName": "Null Check",
            "Result": "PASS" if null_count == 0 else "FAIL",
            "Details": f"Nulls = {null_count}"
        }
    )

    # Duplicate Check
    results.append(
        {
            "RunDate": datetime.now(),
            "TableName": table_name,
            "CheckName": "Duplicate Check",
            "Result": "PASS" if duplicate_count == 0 else "FAIL",
            "Details": f"Duplicates = {duplicate_count}"
        }
    )

quality_df = pd.DataFrame(results)

quality_df.to_sql(
    "data_quality_results",
    con=engine,
    if_exists="append",
    index=False
)

print("\nData Quality Results Saved")