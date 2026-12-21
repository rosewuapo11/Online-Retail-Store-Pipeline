import duckdb

# conn = duckdb.connect('data/online_retail.duckdb')
conn = duckdb.connect('dbt_project_files/dbt_project/dev.duckdb')
conn.execute('CALL stop_ui_server()')
conn.execute('SET ui_local_port = 4300')
conn.execute('CALL start_ui()')
input('UI running, press Enter to close')
conn.close()