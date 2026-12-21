SELECT 
Invoice AS invoice_id,
StockCode AS stock_id,
TRIM(LOWER(Description)) AS description,
Quantity AS  quantity,
InvoiceDate AS invoice_date,
TRY_CAST(Price AS DECIMAL(11, 2)) AS price,
TRY_CAST("Customer ID" AS INT) AS cust_id,
TRIM(LOWER(Country)) AS country,
CURRENT_TIMESTAMP AS loaded_at
FROM {{ref('bronze')}}