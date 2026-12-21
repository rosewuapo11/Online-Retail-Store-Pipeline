import duckdb

with duckdb.connect('data/online_retail.duckdb') as conn:
    conn.execute("""
    CREATE OR REPLACE TABLE online_retail.silver.online_retail AS
    (SELECT
    Invoice AS invoice_id,
    StockCode AS stock_id,
    TRIM(LOWER(Description)) AS description,
    Quantity AS  quantity,
    InvoiceDate AS invoice_date,
    TRY_CAST(Price AS DECIMAL(11, 2)) AS price,
    TRY_CAST("Customer ID" AS INT) AS cust_id,
    TRIM(LOWER(Country)) AS country,
    CURRENT_TIMESTAMP AS loaded_at
    FROM online_retail.bronze.online_retail)
    """)
