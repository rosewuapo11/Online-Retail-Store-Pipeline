import sqlite3
import pandas as pd



df = pd.read_excel("sqlite_load/sqlite_data/sqlite_raw/online_retail_II.xlsx")

with sqlite3.connect("sqlite_load/sqlite_data/online_retail.db") as conn:
    df.to_sql("online_retail", conn, if_exists="replace", index=False)
