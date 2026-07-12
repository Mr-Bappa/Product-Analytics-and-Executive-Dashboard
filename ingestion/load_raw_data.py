from pathlib import Path
import re

import pandas as pd
from sqlalchemy import inspect, text

from ingestion.database import get_database_engine


PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
TARGET_SCHEMA = "raw"


def clean_table_name(file_name: str) -> str:
    """
    Convert a CSV filename into a PostgreSQL-safe table name.

    Example:
        Feature Usage.csv -> feature_usage
    """
    table_name = Path(file_name).stem.lower().strip()
    table_name = re.sub(r"[^a-z0-9]+", "_", table_name)
    table_name = table_name.strip("_")

    if not table_name:
        raise ValueError(f"Could not create table name from: {file_name}")

    return table_name


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardize column names.

    Example:
        Account ID -> account_id
        Signup-Date -> signup_date
    """
    df = df.copy()

    cleaned_columns = []

    for column in df.columns:
        cleaned_column = str(column).lower().strip()
        cleaned_column = re.sub(r"[^a-z0-9]+", "_", cleaned_column)
        cleaned_column = cleaned_column.strip("_")
        cleaned_columns.append(cleaned_column)

    if len(cleaned_columns) != len(set(cleaned_columns)):
        raise ValueError(
            "Duplicate column names were created after standardization."
        )

    df.columns = cleaned_columns

    return df


def load_csv_file(csv_path: Path, engine) -> dict:
    table_name = clean_table_name(csv_path.name)

    print(f"\nProcessing: {csv_path.name}")
    print(f"Target table: {TARGET_SCHEMA}.{table_name}")

    try:
        df = pd.read_csv(
            csv_path,
            low_memory=False,
        )
    except UnicodeDecodeError:
        df = pd.read_csv(
            csv_path,
            encoding="latin-1",
            low_memory=False,
        )

    source_row_count = len(df)

    if df.empty:
        raise ValueError(f"{csv_path.name} contains no records.")

    df = clean_column_names(df)

    # Remove completely empty rows
    df = df.dropna(how="all").copy()

    # Remove fully empty columns
    df = df.dropna(axis=1, how="all").copy()

    cleaned_row_count = len(df)

    df.to_sql(
        name=table_name,
        con=engine,
        schema=TARGET_SCHEMA,
        if_exists="replace",
        index=False,
        chunksize=5000,
        method="multi",
    )

    with engine.connect() as connection:
        database_row_count = connection.execute(
            text(
                f'SELECT COUNT(*) '
                f'FROM "{TARGET_SCHEMA}"."{table_name}"'
            )
        ).scalar_one()

    if database_row_count != cleaned_row_count:
        raise RuntimeError(
            f"Row-count mismatch for {table_name}. "
            f"Expected {cleaned_row_count}, "
            f"loaded {database_row_count}."
        )

    print(f"Source rows: {source_row_count:,}")
    print(f"Rows loaded: {database_row_count:,}")
    print(f"Columns loaded: {len(df.columns):,}")
    print("Status: Success")

    return {
        "file_name": csv_path.name,
        "table_name": f"{TARGET_SCHEMA}.{table_name}",
        "source_rows": source_row_count,
        "loaded_rows": database_row_count,
        "column_count": len(df.columns),
        "status": "success",
    }


def load_all_raw_data() -> None:
    if not RAW_DATA_DIR.exists():
        raise FileNotFoundError(
            f"Raw data directory does not exist: {RAW_DATA_DIR}"
        )

    csv_files = sorted(RAW_DATA_DIR.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError(
            f"No CSV files were found in: {RAW_DATA_DIR}"
        )

    print(f"Found {len(csv_files)} CSV file(s).")

    engine = get_database_engine()
    results = []

    try:
        inspector = inspect(engine)

        if TARGET_SCHEMA not in inspector.get_schema_names():
            raise RuntimeError(
                f"Schema '{TARGET_SCHEMA}' does not exist."
            )

        for csv_path in csv_files:
            try:
                result = load_csv_file(csv_path, engine)
                results.append(result)

            except Exception as exc:
                print(f"Status: Failed")
                print(f"Error: {exc}")

                results.append(
                    {
                        "file_name": csv_path.name,
                        "table_name": None,
                        "source_rows": None,
                        "loaded_rows": None,
                        "column_count": None,
                        "status": f"failed: {exc}",
                    }
                )

    finally:
        engine.dispose()

    summary_df = pd.DataFrame(results)

    print("\n" + "=" * 70)
    print("RAW DATA INGESTION SUMMARY")
    print("=" * 70)

    print(summary_df.to_string(index=False))

    failed_files = summary_df[
        summary_df["status"] != "success"
    ]

    if not failed_files.empty:
        raise RuntimeError(
            f"{len(failed_files)} file(s) failed during ingestion."
        )

    print("\nAll raw CSV files loaded successfully.")


if __name__ == "__main__":
    load_all_raw_data()