import sqlite3
import pandas as pd



df = pd.read_excel("/Users/rosewuapo/Projects/Data Projects/Corner Shop Pipeline/sqlite_load/sqlite_data/sqlite_raw/online_retail_II.xlsx")

with sqlite3.connect("sqlite_loadsqlite_data/online_retail.db") as conn:
    df.to_sql("online_retail", conn, if_exists="replace", index=False)
