
from pathlib import Path
import pandas as pd


class CivicPulseDuplicatePatternInspector:

    def __init__(self):
        try:
            self.raw_folder = Path("data/raw")
        except Exception as e:
            print(f"Initialization error: {e}")

    def inspect_patterns(self):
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

            valid = combined.dropna(
                subset=["REQ_NO"]
            )

            grouped = valid.groupby("REQ_NO").agg(
                row_count=("REQ_NO", "size"),
                source_count=("SOURCE", "nunique"),
                source_combination=(
                    "SOURCE",
                    lambda x: " + ".join(
                        sorted(
                            set(x.dropna().astype(str))
                        )
                    )
                )
            )

            duplicates = grouped[
                grouped["row_count"] > 1
            ].copy()

            same_channel = duplicates[
                duplicates["source_count"] == 1
            ]

            multiple_channels = duplicates[
                duplicates["source_count"] > 1
            ]

            more_than_two = duplicates[
                duplicates["row_count"] > 2
            ]

            print("\nCIVICPULSE DUPLICATE PATTERN ANALYSIS")
            print("=" * 65)

            print(
                f"Total duplicate groups: {len(duplicates)}"
            )

            print(
                f"Same-channel duplicate groups: {len(same_channel)}"
            )

            print(
                f"Multiple-channel duplicate groups: "
                f"{len(multiple_channels)}"
            )

            print(
                f"Groups with more than 2 rows: "
                f"{len(more_than_two)}"
            )

            print("\nSOURCE COMBINATION SUMMARY")
            print("-" * 65)

            print(
                duplicates["source_combination"]
                .value_counts()
                .to_string()
            )

            print("\nDUPLICATE GROUP SIZE SUMMARY")
            print("-" * 65)

            print(
                duplicates["row_count"]
                .value_counts()
                .sort_index()
                .to_string()
            )

            print("\nDuplicate pattern analysis completed.")

        except Exception as e:
            print(f"Duplicate inspection error: {e}")


if __name__ == "__main__":
    inspector = CivicPulseDuplicatePatternInspector()
    inspector.inspect_patterns()
