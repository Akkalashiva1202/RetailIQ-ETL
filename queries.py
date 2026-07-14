import psycopg2
import pandas as pd
from config import DB_CONFIG


def execute_query(query):

    conn = psycopg2.connect(
        host=DB_CONFIG["host"],
        database=DB_CONFIG["database"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        port=DB_CONFIG["port"]
    )

    df = pd.read_sql(query, conn)

    conn.close()

    return df