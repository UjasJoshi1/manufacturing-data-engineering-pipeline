from sqlalchemy import create_engine, text

engine = create_engine(
    "mysql+pymysql://root:winner@127.0.0.1:3306/manufacturing_dw"
)

with engine.begin() as connection:

    connection.execute(
        text("""
        DROP TABLE IF EXISTS dim_product
        """)
    )

    connection.execute(
        text("""
        CREATE TABLE dim_product AS
        SELECT
            ProductID,
            Name,
            ProductNumber,
            Color,
            StandardCost,
            ListPrice,
            ProductLine,
            Class,
            Style
        FROM Product
        """)
    )

print("dim_product created")