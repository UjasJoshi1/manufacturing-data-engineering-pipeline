import pandas as pd

file_path = r"data/AdventureWorks2019Export.xls"

xls = pd.ExcelFile(file_path)

for sheet in xls.sheet_names:

    df = pd.read_excel(
        file_path,
        sheet_name=sheet
    )

    print("\n" + "=" * 60)
    print(f"SHEET: {sheet}")
    print("=" * 60)

    print("\nShape:")
    print(df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nFirst 3 Rows:")
    print(df.head(3))