import sqlite3
import pandas as pd

conn = sqlite3.connect('support_ops.db')

with open('3_business_queries.sql', 'r') as file:
    sql_script = file.read()

# Split the file into individual queries by semicolon
queries = [q.strip() for q in sql_script.split(';') if q.strip()]

for i, query in enumerate(queries, 1):
    print(f"\n{'='*60}")
    print(f"BUSINESS INSIGHT #{i}")
    print(f"{'='*60}")
    result_df = pd.read_sql_query(query, conn)
    print(result_df.to_string(index=False))

conn.close()
