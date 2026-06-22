from database import *

print(dir())
import pandas as pd

import sys

print("PYTHON EXE =", sys.executable)

from database import DATABASE_URL

print("DATABASE URL =", DATABASE_URL)

file_path = r"data/AdventureWorks2019Export.xls"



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