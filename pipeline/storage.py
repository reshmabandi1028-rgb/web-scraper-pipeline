import os
import pandas as pd
from sqlalchemy import create_engine

def save_csv(df, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Saved CSV at {path}")

def save_sqlite(df, path, table_name="books"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    engine = create_engine(f"sqlite:///{path}")
    df.to_sql(table_name, con=engine, if_exists="replace", index=False)
    print(f"Saved SQLite DB at {path}")
