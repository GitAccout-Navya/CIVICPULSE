
from pathlib import Path
import pandas as pd


class CivicPulseDuplicateChecker:

    def __init__(self):
        self.raw_folder = Path("data/raw")

    def check_duplicates(self):
        try:
            files = sorted(
                self.raw_folder.glob("AEFS_requests_*.csv")
            )

            frames = []

            for file in files:
                if file.name.endswith("_targets.csv"):
                    continue

                df = pd.read_csv(
                    file,
                    usecols=["REQ_NO", "SOURCE"]
                )

                frames.append(df)

            combined = pd.concat(
                frames,
                ignore_index=True
            )

            combined["REQ_NO"] = (
                combined["REQ_NO"]
                .astype("string")
                .str.strip()
            )

            valid = combined.dropna(subset=["REQ_NO"])

            grouped = valid.groupby("REQ_NO").agg(
                row_count=("REQ_NO", "size"),
                source_count=("SOURCE", "nunique")
            )

            duplicates = grouped[
                grouped["row_count"] > 1
            ]

            cross_channel = grouped[
                grouped["source_count"] > 1
            ]

            print("\nCIVICPULSE DUPLICATE AUDIT")
            print("=" * 60)

            print(f"Total records: {len(combined)}")
            print(f"Unique request numbers: {len(grouped)}")
            print(f"Duplicate request groups: {len(duplicates)}")

            print(
                "Extra rows in duplicate groups:",
                int((duplicates["row_count"] - 1).sum())
            )

            print(
                "Requests appearing in multiple channels:",
                len(cross_channel)
            )

            print("\nDuplicate audit completed.")

        except Exception as e:
            print(f"Error during duplicate audit: {e}")


if __name__ == "__main__":
    checker = CivicPulseDuplicateChecker()
    checker.check_duplicates()
