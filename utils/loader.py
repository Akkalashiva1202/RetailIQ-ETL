import pandas as pd
from sqlalchemy import create_engine

from config import DB_CONFIG


def get_engine():
    connection_string = (
        f"postgresql+psycopg2://"
        f"{DB_CONFIG['user']}:"
        f"{DB_CONFIG['password']}@"
        f"{DB_CONFIG['host']}:"
        f"{DB_CONFIG['port']}/"
        f"{DB_CONFIG['database']}"
    )

    return create_engine(connection_string)


def load_dataframe(df: pd.DataFrame, table_name: str):
    engine = get_engine()

    try:
        df.to_sql(
            name=table_name,
            con=engine,
            if_exists="append",
            index=False,
            chunksize=1
        )

        print(f"✅ {len(df)} rows inserted into {table_name}")

    except Exception as e:
        print("Database Error:")
        print(e)