
from pathlib import Path
import pandas as pd


class DuplicateDifferenceInspector:

    def __init__(self):
        try:
            self.raw_folder = Path("data/raw")

            self.compare_columns = [
                "RAISED_ON",
                "COMPLETED_ON",
                "CATEGORY",
                "SITE",
                "STATUS",
                "PRIORITY"
            ]

        except Exception as e:
            print(f"Initialization error: {e}")

    def load_data(self):
        try:
            files = sorted(
                self.raw_folder.glob("AEFS_requests_20*.csv")
            )

            frames = []

            for file in files:
                df = pd.read_csv(file)
                df = df[[
                    "REQ_NO",
                    "SOURCE"
                ] + self.compare_columns].copy()

                frames.append(df)

            if not frames:
                raise FileNotFoundError(
                    "No monthly request files found."
                )

            combined = pd.concat(
                frames,
                ignore_index=True
            )

            return combined

        except Exception as e:
            print(f"Data loading error: {e}")
            return None

    def normalize_data(self, df):
        try:
            df["REQ_NO"] = (
                df["REQ_NO"]
                .astype("string")
                .str.strip()
            )

            # Normalize text fields.
            text_columns = [
                "CATEGORY",
                "SITE",
                "STATUS",
                "PRIORITY"
            ]

            for col in text_columns:
                df[col] = (
                    df[col]
                    .astype("string")
                    .str.strip()
                    .str.upper()
                    .replace("", pd.NA)
                )

            # Normalize timestamps so different
            # display formats do not create false differences.
            for col in ["RAISED_ON", "COMPLETED_ON"]:
                df[col] = pd.to_datetime(
                    df[col],
                    format="mixed",
                    dayfirst=True,
                    errors="coerce"
                )

            return df

        except Exception as e:
            print(f"Normalization error: {e}")
            return None

    def inspect_differences(self, df):
        try:
            if df is None:
                return

            valid = df.dropna(
                subset=["REQ_NO"]
            ).copy()

            duplicate_rows = valid[
                valid.duplicated(
                    subset=["REQ_NO"],
                    keep=False
                )
            ]

            difference_counts = {
                col: 0 for col in self.compare_columns
            }

            difference_patterns = {}
            different_groups = 0

            for _, group in duplicate_rows.groupby("REQ_NO"):

                different_fields = []

                for col in self.compare_columns:
                    if group[col].nunique(dropna=False) > 1:
                        difference_counts[col] += 1
                        different_fields.append(col)

                if different_fields:
                    different_groups += 1

                    pattern = " + ".join(different_fields)

                    difference_patterns[pattern] = (
                        difference_patterns.get(pattern, 0) + 1
                    )

            print("\nDUPLICATE FIELD DIFFERENCE ANALYSIS")
            print("=" * 65)

            print(
                f"Duplicate groups with differences: "
                f"{different_groups}"
            )

            print("\nDIFFERENCES BY FIELD")
            print("-" * 65)

            for col, count in difference_counts.items():
                print(f"{col}: {count} groups")

            print("\nCOMBINATIONS OF DIFFERING FIELDS")
            print("-" * 65)

            for pattern, count in sorted(
                difference_patterns.items(),
                key=lambda item: item[1],
                reverse=True
            ):
                print(f"{pattern}: {count} groups")

            print("\nAnalysis completed.")
            print("No request values or personal details displayed.")

        except Exception as e:
            print(f"Difference inspection error: {e}")

    def run(self):
        try:
            df = self.load_data()

            if df is not None:
                df = self.normalize_data(df)
                self.inspect_differences(df)

        except Exception as e:
            print(f"Execution error: {e}")


if __name__ == "__main__":
    inspector = DuplicateDifferenceInspector()
    inspector.run()
