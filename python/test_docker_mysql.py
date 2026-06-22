import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "mysql+pymysql://root:winner@127.0.0.1:3307/manufacturing_dw"
)

df = pd.DataFrame({
    "id": [1, 2, 3],
    "name": ["A", "B", "C"]
})

df.to_sql(
    name="docker_test",
    con=engine,
    if_exists="replace",
    index=False
)

print("Data loaded successfully")