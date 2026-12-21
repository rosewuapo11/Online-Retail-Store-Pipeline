import sqlite3
import pandas as pd

with sqlite3.connect("sqlite_load/sqlite_data/online_retail.db") as conn:
   sqlquery = "SELECT * FROM online_retail"
   df = pd.read_sql_query(sqlquery, conn)
   df.to_csv("dbt_project_files/dbt_project/seeds/online_retail.csv", sep=",", index=False)






