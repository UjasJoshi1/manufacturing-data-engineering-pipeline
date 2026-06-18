from sqlalchemy import create_engine

engine = create_engine(
    "mysql+pymysql://root:winner@127.0.0.1:3306/manufacturing_dw"
)

try:
    with engine.connect() as conn:
        print("Connection Successful!")
except Exception as e:
    print("Connection Failed")
    print(e)