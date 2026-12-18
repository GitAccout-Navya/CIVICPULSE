
from pathlib import Path
import argparse
import re

import duckdb
import pandas as pd


class CivicPulseMonthlyLoader:

    RAW_COLUMNS = [
        "REQ_NO",
        "RAISED_ON",
        "COMPLETED_ON",
        "CATEGORY",
        "SITE",
        "STATUS",
        "SOURCE",
        "RESIDENT",
        "MOBILE",
        "FLAT",
        "PRIORITY",
    ]

    def __init__(self):
        self.raw_dir = Path("data/raw")
        self.db_path = Path("data/processed/monthly_load_check.duckdb")

        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.connection = duckdb.connect(str(self.db_path))

    def scalar(self, query, parameters=None):
        result = self.connection.execute(
            query, parameters or []
        ).fetchall()
        return result[0][0]

    def create_tables(self):
        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS monthly_requests (
                source_file VARCHAR,
                source_row_number BIGINT,
                REQ_NO VARCHAR,
                RAISED_ON VARCHAR,
                COMPLETED_ON VARCHAR,
                CATEGORY VARCHAR,
                SITE VARCHAR,
                STATUS VARCHAR,
                SOURCE VARCHAR,
                RESIDENT VARCHAR,
                MOBILE VARCHAR,
                FLAT VARCHAR,
                PRIORITY VARCHAR,
                loaded_at TIMESTAMP,
                PRIMARY KEY (source_file, source_row_number)
            )
        """)

        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS run_log (
                source_file VARCHAR PRIMARY KEY,
                reporting_month VARCHAR,
                rows_loaded BIGINT,
                status VARCHAR,
                loaded_at TIMESTAMP
            )
        """)

    def reset_tables(self):
        self.connection.execute("DELETE FROM run_log")
        self.connection.execute("DELETE FROM monthly_requests")
        print("Monthly loader tables reset.")

    def get_monthly_files(self, reverse=False):
        files = sorted(
            file for file in self.raw_dir.glob("AEFS_requests_*.csv")
            if not file.name.lower().endswith("_targets.csv")
        )

        if len(files) != 12:
            raise ValueError(
                f"Expected 12 monthly files, but found {len(files)}."
            )

        if reverse:
            files.reverse()

        print(f"Found {len(files)} monthly files.")
        return files

    def load_file(self, file_path):
        file_name = file_path.name

        already_loaded = self.scalar(
            "SELECT COUNT(*) FROM run_log WHERE source_file = ?",
            [file_name]
        )

        if already_loaded:
            print(f"SKIPPED: {file_name} is already loaded.")
            return

        print(f"Loading: {file_name}")

        df = pd.read_csv(
            file_path,
            dtype=str,
            keep_default_na=False
        )

        missing_columns = [
            column for column in self.RAW_COLUMNS
            if column not in df.columns
        ]

        if missing_columns:
            raise ValueError(
                f"{file_name} is missing columns: {missing_columns}"
            )

        df = df[self.RAW_COLUMNS].copy()

        df.insert(0, "source_row_number", range(1, len(df) + 1))
        df.insert(0, "source_file", file_name)

        month_match = re.search(r"(\d{4})_(\d{2})", file_name)

        if not month_match:
            raise ValueError(
                f"Could not identify month in {file_name}"
            )

        reporting_month = (
            f"{month_match.group(1)}-{month_match.group(2)}"
        )

        self.connection.register("monthly_file_data", df)

        try:
            self.connection.execute("BEGIN TRANSACTION")

            self.connection.execute("""
                INSERT INTO monthly_requests (
                    source_file,
                    source_row_number,
                    REQ_NO,
                    RAISED_ON,
                    COMPLETED_ON,
                    CATEGORY,
                    SITE,
                    STATUS,
                    SOURCE,
                    RESIDENT,
                    MOBILE,
                    FLAT,
                    PRIORITY,
                    loaded_at
                )
                SELECT
                    source_file,
                    source_row_number,
                    REQ_NO,
                    RAISED_ON,
                    COMPLETED_ON,
                    CATEGORY,
                    SITE,
                    STATUS,
                    SOURCE,
                    RESIDENT,
                    MOBILE,
                    FLAT,
                    PRIORITY,
                    CURRENT_TIMESTAMP
                FROM monthly_file_data
            """)

            self.connection.execute("""
                INSERT INTO run_log (
                    source_file,
                    reporting_month,
                    rows_loaded,
                    status,
                    loaded_at
                )
                VALUES (?, ?, ?, 'SUCCESS', CURRENT_TIMESTAMP)
            """, [file_name, reporting_month, len(df)])

            self.connection.execute("COMMIT")

            print(
                f"SUCCESS: {len(df)} rows loaded from {file_name}"
            )

        except Exception:
            self.connection.execute("ROLLBACK")
            raise

        finally:
            self.connection.unregister("monthly_file_data")

    def show_run_log(self):
        print("\n========== RUN LOG ==========")

        result = self.connection.execute("""
            SELECT
                source_file,
                reporting_month,
                rows_loaded,
                status
            FROM run_log
            ORDER BY reporting_month
        """).fetchdf()

        if result.empty:
            print("No files loaded yet.")
        else:
            print(result.to_string(index=False))

        print("=============================")

    def verify_counts(self):
        table_count = self.scalar("""
            SELECT COUNT(*) FROM monthly_requests
        """)

        log_count = self.scalar("""
            SELECT COALESCE(SUM(rows_loaded), 0) FROM run_log
        """)

        duplicate_count = self.scalar("""
            SELECT COUNT(*)
            FROM (
                SELECT source_file, source_row_number
                FROM monthly_requests
                GROUP BY source_file, source_row_number
                HAVING COUNT(*) > 1
            )
        """)

        file_count = self.scalar("""
            SELECT COUNT(*) FROM run_log
        """)

        print("\n========== VERIFICATION ==========")
        print(f"Files recorded in run log: {file_count}")
        print(f"Rows in monthly_requests: {table_count}")
        print(f"Rows recorded in run log: {log_count}")
        print(f"Duplicate source-row keys: {duplicate_count}")

        if table_count == log_count and duplicate_count == 0:
            print("PASS: Row counts match and no duplicate keys exist.")
        else:
            print("FAIL: Please investigate the counts or duplicate keys.")

        print("==================================")

    def run(self, limit=None, reverse=False, reset=False):
        try:
            self.create_tables()

            if reset:
                self.reset_tables()

            files = self.get_monthly_files(reverse=reverse)

            if limit is not None:
                files = files[:limit]

            for file_path in files:
                self.load_file(file_path)

            self.show_run_log()
            self.verify_counts()

        finally:
            self.connection.close()


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="CivicPulse monthly file loader"
    )

    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Number of monthly files to load"
    )

    parser.add_argument(
        "--reverse",
        action="store_true",
        help="Load files in reverse order"
    )

    parser.add_argument(
        "--reset",
        action="store_true",
        help="Clear monthly loader tables before loading"
    )

    args = parser.parse_args()

    loader = CivicPulseMonthlyLoader()

    loader.run(
        limit=args.limit,
        reverse=args.reverse,
        reset=args.reset
    )
