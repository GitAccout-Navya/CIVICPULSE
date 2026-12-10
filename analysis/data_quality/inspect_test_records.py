
from pathlib import Path
import pandas as pd


class TestRecordInspector:

    def __init__(self):
        try:
            self.raw_folder = Path("data/raw")
        except Exception as e:
            print(f"Initialization error: {e}")

    def inspect_test_records(self):
        try:
            files = sorted(
                self.raw_folder.glob("AEFS_requests_20*.csv")
            )

            total_test_rows = 0

            print("\nTEST RECORD INSPECTION")
            print("=" * 65)

            for file in files:

                df = pd.read_csv(file)

                test_mask = (
                    df["CATEGORY"]
                    .astype("string")
                    .str.strip()
                    .str.upper()
                    == "TEST"
                )

                test_df = df[test_mask].copy()

                count = len(test_df)
                total_test_rows += count

                print(f"\nFile: {file.name}")
                print(f"TEST rows: {count}")

                if count > 0:

                    print(
                        "Missing REQ_NO:",
                        test_df["REQ_NO"].isna().sum()
                    )

                    print(
                        "Missing RAISED_ON:",
                        test_df["RAISED_ON"].isna().sum()
                    )

                    print(
                        "Missing SITE:",
                        test_df["SITE"].isna().sum()
                    )

                    print(
                        "Missing PRIORITY:",
                        test_df["PRIORITY"].isna().sum()
                    )

            print("\n" + "=" * 65)
            print(f"TOTAL TEST ROWS: {total_test_rows}")

            print("\nInspection completed.")
            print("No personal information displayed.")

        except Exception as e:
            print(f"Inspection error: {e}")


if __name__ == "__main__":
    inspector = TestRecordInspector()
    inspector.inspect_test_records()
