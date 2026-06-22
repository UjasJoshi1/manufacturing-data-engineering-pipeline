import os
from sqlalchemy import create_engine

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://root:winner@127.0.0.1:3307/manufacturing_dw"
)

engine = create_engine(DATABASE_URL)