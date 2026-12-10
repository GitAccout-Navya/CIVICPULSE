
from pathlib import Path
import pandas as pd


class CivicPulseQualityChecker:

    def __init__(self):
        self.raw_folder = Path("data/raw")

        self.safe_columns = [
            "REQ_NO",
            "RAISED_ON",
            "COMPLETED_ON",
            "CATEGORY",
            "SITE",
            "STATUS",
            "SOURCE",
            "PRIORITY"
        ]

    def check_files(self):
        try:
            files = sorted(
                self.raw_folder.glob("AEFS_requests_*.csv")
            )

            expected_columns = None

            print("\nCIVICPULSE DATA QUALITY CHECK")
            print("=" * 65)

            for file in files:

                if file.name.endswith("_targets.csv"):
                    continue

                df = pd.read_csv(file)

                print(f"\nFile: {file.name}")

                current_columns = list(df.columns)

                if expected_columns is None:
                    expected_columns = current_columns

                if current_columns == expected_columns:
                    print("Column structure: MATCH")
                else:
                    print("Column structure: DIFFERENT")

                for column in self.safe_columns:
                    if column in df.columns:
                        missing = df[column].isna().sum()
                        print(f"{column} missing: {missing}")
                    else:
                        print(f"{column}: COLUMN NOT FOUND")

            print("\nQuality check completed.")

        except Exception as e:
            print(f"Error during quality check: {e}")


if __name__ == "__main__":
    checker = CivicPulseQualityChecker()
    checker.check_files()
