
from pathlib import Path
import pandas as pd


class CivicPulseDataInspector:

    def __init__(self):
        self.raw_folder = Path("data/raw")

    def inspect_files(self):
        try:
            csv_files = sorted(
                self.raw_folder.glob("AEFS_requests_*.csv")
            )

            if not csv_files:
                print("No monthly CSV files found.")
                return

            total_rows = 0

            print("\nCIVICPULSE DATA INSPECTION")
            print("=" * 65)

            for file in csv_files:
                if file.name.endswith("_targets.csv"):
                    continue

                df = pd.read_csv(file)

                row_count = len(df)
                total_rows += row_count

                print(f"File: {file.name}")
                print(f"Rows: {row_count}")
                print(f"Columns: {len(df.columns)}")
                print("-" * 65)

            print(f"\nTOTAL MONTHLY ROWS: {total_rows}")

        except Exception as e:
            print(f"Error while inspecting files: {e}")


if __name__ == "__main__":
    inspector = CivicPulseDataInspector()
    inspector.inspect_files()
