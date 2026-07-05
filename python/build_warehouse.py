from sqlalchemy import text
from database import engine

with engine.begin() as connection:

    # -------------------------
    # Product Dimension
    # -------------------------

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
        FROM product
        """)
    )

    print("dim_product created")

    # -------------------------
    # Inventory Fact Table
    # -------------------------

    connection.execute(
        text("""
        DROP TABLE IF EXISTS fact_inventory_transactions
        """)
    )

    connection.execute(
        text("""
        CREATE TABLE fact_inventory_transactions AS
        SELECT
            TransactionID,
            ProductID,
            TransactionDate,
            Quantity,
            ActualCost
        FROM transactionhistory
        """)
    )

    print("fact_inventory_transactions created")

    # -------------------------
    # Data Quality Results
    # -------------------------

    connection.execute(
        text("""
        CREATE TABLE IF NOT EXISTS data_quality_results
        (
            RunDate DATETIME,
            TableName VARCHAR(100),
            CheckName VARCHAR(255),
            Result VARCHAR(10),
            Details TEXT
        )
        """)
    )

    print("data_quality_results table created")

    # -------------------------
# Product Performance Summary
# -------------------------

    connection.execute(
        text("""
        DROP TABLE IF EXISTS product_performance_summary
        """)
    )

    connection.execute(
        text("""
        CREATE TABLE product_performance_summary AS
        SELECT
            p.ProductID,
            p.Name,
            COUNT(t.TransactionID) AS TotalTransactions,
            SUM(t.Quantity) AS TotalQuantity,
            ROUND(SUM(t.ActualCost), 2) AS TotalCost
        FROM dim_product p
        LEFT JOIN fact_inventory_transactions t
            ON p.ProductID = t.ProductID
        GROUP BY
            p.ProductID,
            p.Name
        """)
    )

    print("product_performance_summary created")

    # -------------------------
    # Monthly Inventory Summary
    # -------------------------

    connection.execute(
        text("""
        DROP TABLE IF EXISTS monthly_inventory_summary
        """)
    )

    connection.execute(
        text("""
        CREATE TABLE monthly_inventory_summary AS
        SELECT
            DATE_FORMAT(TransactionDate,'%Y-%m') AS Month,
            COUNT(TransactionID) AS TotalTransactions,
            SUM(Quantity) AS TotalQuantity,
            ROUND(SUM(ActualCost),2) AS TotalCost
        FROM fact_inventory_transactions
        GROUP BY DATE_FORMAT(TransactionDate,'%Y-%m')
        ORDER BY Month
        """)
    )

    print("monthly_inventory_summary created")