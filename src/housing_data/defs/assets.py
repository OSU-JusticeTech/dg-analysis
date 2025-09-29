import dagster as dg
from dagster_duckdb import DuckDBResource

import pandas as pd

@dg.asset
def cases(duckdb: DuckDBResource):
    #return "data/-cases.csv"
    url = "data/historic-cases.csv"

    raw_df = pd.read_csv(url, dtype={"ZIP": str, "ZIP.1": str})

    print("bla", raw_df)
    print(raw_df.dtypes)

    # Construct DuckDB connection
    with duckdb.get_connection() as conn:
        # Use the data from the CSV to create or update a table
        conn.execute(
            "CREATE TABLE IF NOT EXISTS raw_cases AS SELECT * FROM raw_df"
        )
        if not conn.fetchall():
            conn.execute("INSERT INTO raw_cases SELECT * FROM raw_df")

