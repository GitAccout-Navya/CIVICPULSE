
import duckdb
import pandas as pd
import hashlib
import re

from pathlib import Path


def calculate_file_hash(file_path):
    """Generate a SHA-256 fingerprint for the CSV file."""

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def load_monthly_file(csv_path, db_path):

    csv_path = Path(csv_path)
    db_path = Path(db_path)

    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    # Extract month from filename
    match = re.search(r"(\d{4}_\d{2})", csv_path.name)

    if not match:
        raise ValueError("Month could not be identified from filename.")

    month_key = match.group(1)

    # Calculate file fingerprint
    file_hash = calculate_file_hash(csv_path)

    # Read CSV without changing original values
    df = pd.read_csv(
        csv_path,
        dtype=str,
        keep_default_na=False
    )

    # Add month information
    df["SOURCE_MONTH"] = month_key

    # Create database folder if required
    db_path.parent.mkdir(parents=True, exist_ok=True)

    # Connect to DuckDB
    connection = duckdb.connect(str(db_path))

    try:

        # Create monthly load tracking table
        connection.execute("""
            CREATE TABLE IF NOT EXISTS loaded_months (
                month_key VARCHAR PRIMARY KEY,
                file_hash VARCHAR,
                rows_loaded BIGINT
            )
        """)

        # Check whether this month was already loaded
        existing = connection.execute(
            """
            SELECT file_hash, rows_loaded
            FROM loaded_months
            WHERE month_key = ?
            """,
            [month_key]
        ).fetchone()

        if existing:

            previous_hash, previous_rows = existing

            if previous_hash == file_hash:

                total_rows = connection.execute(
                    "SELECT COUNT(*) FROM requests"
                ).fetchone()[0]

                print("\nMonth already loaded. Skipping insertion.")

                return {
                    "month": month_key,
                    "status": "SKIPPED",
                    "rows_read": len(df),
                    "rows_inserted": 0,
                    "rows_in_month": previous_rows,
                    "total_rows": total_rows
                }

            raise ValueError(
                f"{month_key} is already loaded, "
                "but the CSV file has changed."
            )

        # Register Pandas DataFrame with DuckDB
        connection.register("monthly_data", df)

        connection.execute("BEGIN TRANSACTION")

        # Create request table using CSV structure
        connection.execute("""
            CREATE TABLE IF NOT EXISTS requests AS
            SELECT * FROM monthly_data
            WHERE 1 = 0
        """)

        # Insert all source records
        connection.execute("""
            INSERT INTO requests
            SELECT * FROM monthly_data
        """)

        # Record successful monthly load
        connection.execute(
            """
            INSERT INTO loaded_months
            VALUES (?, ?, ?)
            """,
            [month_key, file_hash, len(df)]
        )

        connection.execute("COMMIT")

        total_rows = connection.execute(
            "SELECT COUNT(*) FROM requests"
        ).fetchone()[0]

        return {
            "month": month_key,
            "status": "LOADED",
            "rows_read": len(df),
            "rows_inserted": len(df),
            "rows_in_month": len(df),
            "total_rows": total_rows
        }

    except Exception:
        try:
            connection.execute("ROLLBACK")
        except Exception:
            pass

        raise

    finally:
        connection.close()
