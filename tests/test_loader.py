
import unittest
import tempfile
from pathlib import Path

import pandas as pd
import duckdb

from src.loader.load_monthly import load_monthly_file


class MonthlyLoaderTests(unittest.TestCase):

    def setUp(self):
        # Create a temporary folder for test files.
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_folder = Path(self.temp_dir.name)

        self.csv_path = self.test_folder / "test_requests.csv"
        self.db_path = self.test_folder / "test.duckdb"

        # Synthetic data only. No real resident information.
        test_data = pd.DataFrame({
            "REQ_NO": ["TEST001", "TEST002", "TEST003"],
            "RAISED_ON": [
                "01-11-2025 10:00",
                "02-11-2025 11:00",
                "03-11-2025 12:00"
            ],
            "COMPLETED_ON": [
                "01-11-2025 12:00",
                None,
                "03-11-2025 14:00"
            ],
            "CATEGORY": [
                "PLUMBING",
                "ELECTRICAL",
                "CARPENTRY"
            ],
            "SITE": ["SITE_A", "SITE_B", "SITE_A"],
            "STATUS": ["COMPLETED", "OPEN", "COMPLETED"],
            "SOURCE": ["APP", "HELPDESK", "APP"],
            "RESIDENT": ["Test User 1", "Test User 2", "Test User 3"],
            "MOBILE": ["0000000001", "0000000002", "0000000003"],
            "FLAT": ["A-101", "B-202", "A-303"],
            "PRIORITY": ["P2", "P3", "P1"]
        })

        test_data.to_csv(self.csv_path, index=False)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_monthly_file_load(self):
        load_monthly_file(self.csv_path, self.db_path)

        con = duckdb.connect(str(self.db_path), read_only=True)

        raw_count = con.execute("""
            SELECT COUNT(*)
            FROM raw_requests
            WHERE source_file = 'test_requests.csv'
        """).fetchone()[0]

        run_log = con.execute("""
            SELECT rows_read, rows_loaded, rows_set_aside, status
            FROM run_log
        """).fetchone()

        con.close()

        self.assertEqual(raw_count, 3)
        self.assertEqual(run_log, (3, 3, 0, "SUCCESS"))

    def test_rerun_does_not_duplicate_raw_records(self):
        load_monthly_file(self.csv_path, self.db_path)
        load_monthly_file(self.csv_path, self.db_path)

        con = duckdb.connect(str(self.db_path), read_only=True)

        raw_count = con.execute("""
            SELECT COUNT(*)
            FROM raw_requests
        """).fetchone()[0]

        run_count = con.execute("""
            SELECT COUNT(*)
            FROM run_log
        """).fetchone()[0]

        con.close()

        self.assertEqual(raw_count, 3)
        self.assertEqual(run_count, 2)


if __name__ == "__main__":
    unittest.main()
