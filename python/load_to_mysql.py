import pandas as pd
from sqlalchemy import create_engine

file_path = r"data/AdventureWorks2019Export.xls"

engine = create_engine(
    "mysql+pymysql://root:winner@127.0.0.1:3306/manufacturing_dw"
)

xls = pd.ExcelFile(file_path)

for sheet in xls.sheet_names:

    df = pd.read_excel(
        file_path,
        sheet_name=sheet
    )

    table_name = sheet.lower()

    print(f"Loading {sheet}...")

    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="replace",
        index=False
    )

    print(f"{sheet} loaded successfully.")