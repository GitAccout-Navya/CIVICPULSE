
import unittest
import tempfile

from pathlib import Path

from src.loader import load_monthly_file


# Find the project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Original November CSV file
CSV_FILE = PROJECT_ROOT / "data" / "AEFS_requests_2025_11.csv"


class RepeatLoadTest(unittest.TestCase):

    def test_repeat_load(self):

        # Create a separate temporary database
        with tempfile.TemporaryDirectory() as temp_dir:

            test_database = Path(temp_dir) / "test.duckdb"

            # FIRST LOAD
            first_result = load_monthly_file(
                CSV_FILE,
                test_database
            )

            first_count = first_result["total_rows"]

            print("\nFirst load row count:", first_count)

            # SECOND LOAD - same CSV file
            second_result = load_monthly_file(
                CSV_FILE,
                test_database
            )

            second_count = second_result["total_rows"]

            print("Second load row count:", second_count)

            # Verify both executions
            self.assertEqual(
                first_result["status"],
                "LOADED"
            )

            self.assertEqual(
                second_result["status"],
                "SKIPPED"
            )

            # Main repeat-load assertion
            self.assertEqual(
                first_count,
                second_count,
                "Row counts changed after loading the same month twice!"
            )


if __name__ == "__main__":
    unittest.main()
