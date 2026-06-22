from sqlalchemy import text
from database import engine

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