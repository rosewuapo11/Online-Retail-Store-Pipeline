import sqlite3
import pandas as pd

with sqlite3.connect("sqlite_load/sqlite_data/online_retail.db") as conn:
   sqlquery = "SELECT * FROM online_retail"
   df = pd.read_sql_query(sqlquery, conn)
   df.to_csv("data/online_retail.csv", sep=",", index=False)






