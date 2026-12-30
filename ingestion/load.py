import duckdb
from pathlib import Path

csv_path = Path("online_retail.csv")

conn = duckdb.connect('data/online_retail.duckdb')
conn.execute('DROP TABLE IF EXISTS online_retail' )
conn.execute("CREATE SCHEMA IF NOT EXISTS bronze")
conn.execute("CREATE OR REPLACE TABLE bronze.online_retail AS SELECT * FROM read_csv_auto('data/online_retail.csv')")
print(conn.sql("SELECT * FROM bronze.online_retail"))
