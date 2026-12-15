
from pathlib import Path
from datetime import datetime, timezone
import argparse
import uuid

import pandas as pd
import duckdb


def load_monthly_file(input_path, database_path):
    input_path = Path(input_path)
    database_path = Path(database_path)

    if not input_path.exists():
        raise FileNotFoundError(f"CSV file not found: {input_path}")

    database_path.parent.mkdir(parents=True, exist_ok=True)

    # Read original CSV. Keep MOBILE as text.
    df = pd.read_csv(
        input_path,
        dtype={"MOBILE": "string"}
    )

    rows_read = len(df)
    rows_loaded = rows_read
    rows_set_aside = 0

    # Calculate aggregate quality checks.
    duplicate_rows = int(df["REQ_NO"].duplicated().sum())
    missing_site = int(df["SITE"].isna().sum())
    missing_priority = int(df["PRIORITY"].isna().sum())
    missing_completion = int(df["COMPLETED_ON"].isna().sum())

    excluded_categories = (
        df["CATEGORY"]
        .str.strip()
        .str.upper()
        .isin(["AMENITY BOOKING", "VISITOR PASS"])
    )

    potential_excluded = int(excluded_categories.sum())

    source_file = input_path.name
    run_id = str(uuid.uuid4())
    loaded_at = datetime.now(timezone.utc).replace(tzinfo=None)

    con = duckdb.connect(str(database_path))

    try:
        con.register("incoming_df", df)

        # Create raw table using the source columns.
        con.execute("""
            CREATE TABLE IF NOT EXISTS raw_requests AS
            SELECT *,
                   CAST(NULL AS VARCHAR) AS source_file
            FROM incoming_df
            WHERE 1 = 0
        """)

        # Store aggregate validation results.
        con.execute("""
            CREATE TABLE IF NOT EXISTS validation_summary (
                source_file VARCHAR,
                checked_at TIMESTAMP,
                duplicate_rows INTEGER,
                missing_site INTEGER,
                missing_priority INTEGER,
                missing_completion INTEGER,
                potential_excluded INTEGER
            )
        """)

        # Create run log.
        con.execute("""
            CREATE TABLE IF NOT EXISTS run_log (
                run_id VARCHAR,
                source_file VARCHAR,
                loaded_at TIMESTAMP,
                rows_read INTEGER,
                rows_loaded INTEGER,
                rows_set_aside INTEGER,
                status VARCHAR
            )
        """)

        con.execute("BEGIN TRANSACTION")

        # Make reruns idempotent for this source file.
        con.execute(
            "DELETE FROM raw_requests WHERE source_file = ?",
            [source_file]
        )

        con.execute(
            "DELETE FROM validation_summary WHERE source_file = ?",
            [source_file]
        )

        # Load every original row into the raw layer.
        con.execute("""
            INSERT INTO raw_requests
            SELECT *, ? AS source_file
            FROM incoming_df
        """, [source_file])

        # Save aggregate checks only. No resident details.
        con.execute("""
            INSERT INTO validation_summary VALUES (?, ?, ?, ?, ?, ?, ?)
        """, [
            source_file,
            loaded_at,
            duplicate_rows,
            missing_site,
            missing_priority,
            missing_completion,
            potential_excluded
        ])

        # Record reconciliation in the run log.
        con.execute("""
            INSERT INTO run_log VALUES (?, ?, ?, ?, ?, ?, ?)
        """, [
            run_id,
            source_file,
            loaded_at,
            rows_read,
            rows_loaded,
            rows_set_aside,
            "SUCCESS"
        ])

        con.execute("COMMIT")

    except Exception:
        con.execute("ROLLBACK")
        raise

    finally:
        con.unregister("incoming_df")
        con.close()

    print("\n--- CIVICPULSE MONTHLY LOAD RESULT ---")
    print("Source file:", source_file)
    print("Rows read:", rows_read)
    print("Rows loaded:", rows_loaded)
    print("Rows set aside:", rows_set_aside)
    print("Reconciliation:", rows_read == rows_loaded + rows_set_aside)
    print("Database:", database_path)

    print("\n--- VALIDATION SUMMARY ---")
    print("Duplicate request rows:", duplicate_rows)
    print("Missing SITE:", missing_site)
    print("Missing PRIORITY:", missing_priority)
    print("Missing COMPLETED_ON:", missing_completion)
    print("Potential excluded categories:", potential_excluded)

    print("\nLoad completed successfully!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Load a monthly AEFS CSV file into DuckDB."
    )

    parser.add_argument(
        "--input",
        default=r"D:\LogicVeda_Tech\DataSet\Extracted\AEFS_requests_2025_11.csv"
    )

    parser.add_argument(
        "--database",
        default=r"D:\LogicVeda_Tech\DataSet\CivicPulse.duckdb"
    )

    args = parser.parse_args()

    load_monthly_file(args.input, args.database)
