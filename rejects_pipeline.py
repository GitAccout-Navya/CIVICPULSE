
from pathlib import Path
from datetime import datetime, timezone

import pandas as pd
import duckdb


class CivicPulseRejectsPipeline:

    REASON_CODES = {
        "MISSING_REQ_NO": "Request number is missing.",
        "MISSING_RAISED_ON": "Request raised timestamp is missing.",
        "MISSING_COMPLETED_ON": "Completion timestamp is missing.",
        "MISSING_SITE": "Site information is missing.",
        "MISSING_PRIORITY": "Request priority is missing.",
        "INVALID_RAISED_ON": "Raised timestamp cannot be parsed.",
        "INVALID_COMPLETED_ON": "Completion timestamp cannot be parsed.",
        "COMPLETION_BEFORE_RAISED": "Completion timestamp is earlier than raised timestamp.",
        "DUPLICATE_REQUEST": "Request number appears in multiple records.",
        "TEST_RECORD": "Record is identified as a test record.",
        "UNKNOWN_PRIORITY": "Priority is not covered by approved priority rules.",
        "UNKNOWN_STATUS": "Request status is not recognized.",
        "CATEGORY_MAPPING_REQUIRED": "Category needs an approved standard mapping.",
        "SOURCE_MONTH_MISMATCH": "Raised month differs from source filename month.",
        "OUTSIDE_REPORTING_PERIOD": "Request date falls outside reporting period."
    }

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
        "PRIORITY"
    ]

    def __init__(self):
        try:
            self.raw_folder = Path("data/raw")
            self.database_folder = Path("data/processed")
            self.database_path = (
                self.database_folder / "civicpulse.duckdb"
            )

            self.database_folder.mkdir(
                parents=True,
                exist_ok=True
            )

            self.connection = duckdb.connect(
                str(self.database_path)
            )

            self.record_counter = 0
            self.test_record_id = None

            print("Database connection established.")

        except Exception as e:
            print(f"Initialization error: {e}")
            raise

    def create_tables(self):
        try:
            self.connection.execute("""
                CREATE TABLE IF NOT EXISTS raw_requests (
                    record_id BIGINT PRIMARY KEY,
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
                    source_file VARCHAR,
                    loaded_at TIMESTAMP
                )
            """)

            self.connection.execute("""
                CREATE TABLE IF NOT EXISTS loaded_requests (
                    record_id BIGINT PRIMARY KEY,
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
                    source_file VARCHAR,
                    loaded_at TIMESTAMP
                )
            """)

            self.connection.execute("""
                CREATE TABLE IF NOT EXISTS rejects (
                    reject_id BIGINT PRIMARY KEY,
                    record_id BIGINT,
                    REQ_NO VARCHAR,
                    reason_code VARCHAR,
                    reason_description VARCHAR,
                    source_file VARCHAR,
                    detected_at TIMESTAMP
                )
            """)

            print("Database tables created or verified.")

        except Exception as e:
            print(f"Table creation error: {e}")
            raise

    def reset_pipeline_tables(self):
        try:
            self.connection.execute("DELETE FROM rejects")
            self.connection.execute("DELETE FROM loaded_requests")
            self.connection.execute("DELETE FROM raw_requests")

            print("Previous pipeline data cleared safely.")

        except Exception as e:
            print(f"Table reset error: {e}")
            raise

    def load_raw_files(self):
        try:
            files = sorted(
                file
                for file in self.raw_folder.glob(
                    "AEFS_requests_*.csv"
                )
                if not file.name.endswith("_targets.csv")
            )

            if not files:
                raise FileNotFoundError(
                    "No monthly request CSV files found."
                )

            total_rows = 0

            for file in files:

                df = pd.read_csv(
                    file,
                    dtype=str,
                    keep_default_na=False
                )

                missing_columns = [
                    column
                    for column in self.RAW_COLUMNS
                    if column not in df.columns
                ]

                if missing_columns:
                    raise ValueError(
                        f"Missing columns in {file.name}: "
                        f"{missing_columns}"
                    )

                df = df[self.RAW_COLUMNS].copy()

                start_id = self.record_counter + 1

                df.insert(
                    0,
                    "record_id",
                    range(
                        start_id,
                        start_id + len(df)
                    )
                )

                self.record_counter += len(df)

                df["source_file"] = file.name

                df["loaded_at"] = datetime.now(
                    timezone.utc
                )

                self.connection.register(
                    "current_file",
                    df
                )

                self.connection.execute("""
                    INSERT INTO raw_requests
                    SELECT * FROM current_file
                """)

                self.connection.unregister(
                    "current_file"
                )

                total_rows += len(df)

                print(
                    f"Loaded {len(df)} rows from {file.name}"
                )

            print(
                f"\nTotal raw records loaded: {total_rows}"
            )

            return total_rows

        except Exception as e:
            print(f"Raw loading error: {e}")
            raise

    def validate_record(self, record):
        try:
            issues = []

            def is_missing(value):
                return str(value).strip() == ""

            if is_missing(record["REQ_NO"]):
                issues.append("MISSING_REQ_NO")

            if is_missing(record["RAISED_ON"]):
                issues.append("MISSING_RAISED_ON")

            if is_missing(record["SITE"]):
                issues.append("MISSING_SITE")

            if is_missing(record["PRIORITY"]):
                issues.append("MISSING_PRIORITY")

            raised = pd.to_datetime(
                record["RAISED_ON"],
                format="mixed",
                dayfirst=True,
                errors="coerce"
            )

            completed_value = record["COMPLETED_ON"]
            completed = pd.NaT

            # Blank completion dates are not automatically rejected.
            # OPEN requests may legitimately have no completion date.
            if not is_missing(completed_value):

                completed = pd.to_datetime(
                    completed_value,
                    format="mixed",
                    dayfirst=True,
                    errors="coerce"
                )

                if pd.isna(completed):
                    issues.append("INVALID_COMPLETED_ON")

            if (
                not is_missing(record["RAISED_ON"])
                and pd.isna(raised)
            ):
                issues.append("INVALID_RAISED_ON")

            if (
                not pd.isna(raised)
                and not pd.isna(completed)
                and completed < raised
            ):
                issues.append(
                    "COMPLETION_BEFORE_RAISED"
                )

            return issues

        except Exception as e:
            print(f"Record validation error: {e}")
            raise

    def insert_rejects(self, issue_records):
        try:
            if not issue_records:
                return

            rows = []

            for item in issue_records:
                rows.append((
                    item["record_id"],
                    item["REQ_NO"],
                    item["reason_code"],
                    item["reason_description"],
                    item["source_file"],
                    item["detected_at"]
                ))

            existing_count = self.connection.execute("""
                SELECT COALESCE(MAX(reject_id), 0)
                FROM rejects
            """).fetchone()[0]

            start_id = existing_count + 1

            insert_rows = [
                (start_id + index, *row)
                for index, row in enumerate(rows)
            ]

            self.connection.executemany("""
                INSERT INTO rejects (
                    reject_id,
                    record_id,
                    REQ_NO,
                    reason_code,
                    reason_description,
                    source_file,
                    detected_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, insert_rows)

            print(
                f"Inserted {len(insert_rows)} rejection issues."
            )

        except Exception as e:
            print(f"Reject insertion error: {e}")
            raise

    def validate_all_records(self):
        try:
            raw_df = self.connection.execute("""
                SELECT *
                FROM raw_requests
                ORDER BY record_id
            """).df()

            issue_records = []

            for _, record in raw_df.iterrows():

                issues = self.validate_record(record)

                for reason_code in issues:

                    issue_records.append({
                        "record_id": int(
                            record["record_id"]
                        ),
                        "REQ_NO": record["REQ_NO"],
                        "reason_code": reason_code,
                        "reason_description": (
                            self.REASON_CODES[reason_code]
                        ),
                        "source_file": record["source_file"],
                        "detected_at": datetime.now(
                            timezone.utc
                        )
                    })

            self.insert_rejects(issue_records)

            rejected_count = len({
                item["record_id"]
                for item in issue_records
            })

            print("\nValidation completed.")
            print(
                f"Rejected records: {rejected_count}"
            )
            print(
                f"Total validation issues: "
                f"{len(issue_records)}"
            )

            return rejected_count

        except Exception as e:
            print(f"Validation process error: {e}")
            raise

    def load_valid_records(self):
        try:
            self.connection.execute("""
                INSERT INTO loaded_requests
                SELECT *
                FROM raw_requests
                WHERE record_id NOT IN (
                    SELECT DISTINCT record_id
                    FROM rejects
                )
            """)

            count = self.connection.execute("""
                SELECT COUNT(*)
                FROM loaded_requests
            """).fetchone()[0]

            print(
                f"Valid records loaded: {count}"
            )

            return count

        except Exception as e:
            print(f"Valid record loading error: {e}")
            raise

    def test_known_bad_record(self):
        try:
            test_record = {
                "REQ_NO": "WEEK2_TEST_001",
                "RAISED_ON": "",
                "COMPLETED_ON": "",
                "CATEGORY": "TEST",
                "SITE": "TEST SITE",
                "STATUS": "OPEN",
                "SOURCE": "TEST",
                "RESIDENT": "",
                "MOBILE": "",
                "FLAT": "",
                "PRIORITY": "P3"
            }

            test_df = pd.DataFrame([test_record])

            self.record_counter += 1

            self.test_record_id = self.record_counter

            test_df.insert(
                0,
                "record_id",
                [self.test_record_id]
            )

            test_df["source_file"] = (
                "week2_test_record.csv"
            )

            test_df["loaded_at"] = datetime.now(
                timezone.utc
            )

            self.connection.register(
                "test_raw_record",
                test_df
            )

            self.connection.execute("""
                INSERT INTO raw_requests
                SELECT * FROM test_raw_record
            """)

            self.connection.unregister(
                "test_raw_record"
            )

            issues = self.validate_record(test_record)

            issue_records = []

            for reason_code in issues:

                issue_records.append({
                    "record_id": self.test_record_id,
                    "REQ_NO": test_record["REQ_NO"],
                    "reason_code": reason_code,
                    "reason_description": (
                        self.REASON_CODES[reason_code]
                    ),
                    "source_file": (
                        "week2_test_record.csv"
                    ),
                    "detected_at": datetime.now(
                        timezone.utc
                    )
                })

            self.insert_rejects(issue_records)

            result = self.connection.execute("""
                SELECT
                    reason_code,
                    reason_description,
                    source_file
                FROM rejects
                WHERE record_id = ?
            """, [self.test_record_id]).df()

            print("\nKNOWN BAD RECORD TEST")

            print(
                result.to_string(index=False)
            )

            if (
                "MISSING_RAISED_ON"
                in result["reason_code"].tolist()
            ):
                print(
                    "PASS: Test record is stored in rejects."
                )
            else:
                raise AssertionError(
                    "Test record was not rejected correctly."
                )

        except Exception as e:
            print(f"Test record error: {e}")
            raise

    def show_reject_summary(self):
        try:
            result = self.connection.execute("""
                SELECT
                    reason_code,
                    reason_description,
                    COUNT(*) AS issue_count
                FROM rejects
                GROUP BY
                    reason_code,
                    reason_description
                ORDER BY reason_code
            """).df()

            print("\nREJECT SUMMARY")

            if result.empty:
                print("No rejected records found.")
            else:
                print(
                    result.to_string(index=False)
                )

        except Exception as e:
            print(f"Reject summary error: {e}")
            raise

    def verify_counts(self):
        try:
            raw_count = self.connection.execute("""
                SELECT COUNT(*)
                FROM raw_requests
            """).fetchone()[0]

            loaded_count = self.connection.execute("""
                SELECT COUNT(*)
                FROM loaded_requests
            """).fetchone()[0]

            rejected_count = self.connection.execute("""
                SELECT COUNT(DISTINCT record_id)
                FROM rejects
            """).fetchone()[0]

            issue_count = self.connection.execute("""
                SELECT COUNT(*)
                FROM rejects
            """).fetchone()[0]

            accounted_count = (
                loaded_count + rejected_count
            )

            print("\nROW COUNT RECONCILIATION")
            print("-" * 40)

            print(f"Raw records: {raw_count}")
            print(
                f"Valid loaded records: {loaded_count}"
            )
            print(
                f"Rejected records: {rejected_count}"
            )
            print(
                f"Total rejection issues: {issue_count}"
            )
            print(
                f"Accounted records: {accounted_count}"
            )

            if raw_count == accounted_count:
                print(
                    "PASS: All raw records are accounted for."
                )
            else:
                print(
                    "FAIL: Row counts do not match."
                )

            return raw_count == accounted_count

        except Exception as e:
            print(f"Count verification error: {e}")
            raise

    def run_pipeline(self):
        try:
            print("\nCIVICPULSE REJECTS PIPELINE")
            print("=" * 45)

            self.create_tables()

            self.reset_pipeline_tables()

            self.load_raw_files()

            self.validate_all_records()

            self.test_known_bad_record()

            self.load_valid_records()

            self.show_reject_summary()

            counts_passed = self.verify_counts()

            if not counts_passed:
                raise AssertionError(
                    "Row count reconciliation failed."
                )

            print(
                "\nPipeline execution completed successfully."
            )

        except Exception as e:
            print(
                f"Pipeline execution failed: {e}"
            )
            raise

        finally:
            self.connection.close()


if __name__ == "__main__":

    pipeline = CivicPulseRejectsPipeline()

    pipeline.run_pipeline()
