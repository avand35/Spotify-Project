import os
import pandas as pd
import psycopg2
import re
import sys
import os

# Add the parent directory to sys.path so you can import config
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from config import DB_CONFIG
DATA_FOLDER = '/Users/avanedaei/Desktop/github/spotify_etl_project/data/raw/data'

def clean_name(name):
    return re.sub(r'\W+', '_', name.lower())

def load_data_from_csv(df, table_name):

    # Clean column names
    df.columns = [clean_name(col) for col in df.columns]

    # Generate column definitions
    col_defs = [f"{col} TEXT" for col in df.columns]

    # Build CREATE TABLE SQL
    create_table_sql = f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            {', '.join(col_defs)}
        )
    """

    # Build INSERT INTO SQL
    placeholders = ', '.join(['%s'] * len(df.columns))
    insert_sql = f"""
        INSERT INTO {table_name} ({', '.join(df.columns)})
        VALUES ({placeholders})
    """

    # Connect and load
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    cur.execute(create_table_sql)

    for _, row in df.iterrows():
        cur.execute(insert_sql, tuple(row.astype(str)))

    conn.commit()
    cur.close()
    conn.close()

    print(f"✅ Loaded '{table_name}'.csv into table '{table_name}'")


if __name__ == "__main__":
    load_data_from_csv()
