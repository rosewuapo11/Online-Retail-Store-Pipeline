import duckdb
import pandas as pd

conn = duckdb.connect('data/online_retail.duckdb', read_only=True)
    # print(conn.sql("SELECT * FROM online_retail LIMIT 10"))


print(conn.sql("DESCRIBE online_retail"))

    #print(conn.sql("""
     #   ALTER TABLE online_retail
      #  ALTER COLUMN CustomerID INTEGER;
    #""")) '''

print('All unique Stock Codes and their descriptions:')
print(conn.sql("""
    SELECT DISTINCT StockCode, Description FROM online_retail
"""))

df = conn.sql("SELECT * FROM online_retail").df()
missing_values = df.isnull().sum()
values = df.count()
all_values = missing_values + values
missing_percentage: float = (missing_values / all_values) * 100
print(f"Amount of missing values: {missing_values}")
print(f"Percentage of missing values: {missing_percentage}")
# You can drop missing values in descrption as only 0.5% are missing 
# Investigate the missing values in CustomerID

print(conn.sql("""
    SELECT * FROM online_retail 
    WHERE "Customer ID" IS NULL
"""))
print(conn.sql("""
    SELECT * FROM online_retail 
    WHERE "Customer ID" IS NULL OR "Quantity" < 0 OR "Price" <= 0
"""))
#If there is a C before invoice no it is a cancelled order.

print('All unique Countries:')
countries = conn.sql("""
    SELECT DISTINCT Country FROM online_retail 
""")
for country in countries.fetchall():
    print(country[0])

conn.close()