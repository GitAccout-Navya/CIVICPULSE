
from pathlib import Path
import pandas as pd


class CivicPulseDuplicateRecordComparator:

    def __init__(self):
        try:
            self.raw_folder = Path("data/raw")

            self.compare_columns = [
                "REQ_NO",
                "RAISED_ON",
                "COMPLETED_ON",
                "CATEGORY",
                "SITE",
                "STATUS",
                "SOURCE",
                "PRIORITY"
            ]

        except Exception as e:
            print(f"Initialization error: {e}")

    def load_request_files(self):
        try:
            # Select only monthly request files.
            # The targets file is excluded.
            files = sorted(
                self.raw_folder.glob(
                    "AEFS_requests_20*.csv"
                )
            )

            if not files:
                raise FileNotFoundError(
                    "No monthly request files found."
                )

            frames = []

            for file in files:

                df = pd.read_csv(file)

                missing_columns = [
                    col for col in self.compare_columns
                    if col not in df.columns
                ]

                if missing_columns:
                    print(
                        f"Skipping {file.name}: "
                        f"Missing columns {missing_columns}"
                    )
                    continue

                df = df[self.compare_columns].copy()

                frames.append(df)

            if not frames:
                raise ValueError(
                    "No valid request files were loaded."
                )

            combined = pd.concat(
                frames,
                ignore_index=True
            )

            print(
                f"Monthly files loaded: {len(frames)}"
            )

            print(
                f"Total records loaded: {len(combined)}"
            )

            return combined

        except Exception as e:
            print(f"File loading error: {e}")
            return None

    def compare_duplicates(self, df):
        try:
            if df is None or df.empty:
                print("No records available for comparison.")
                return

            # Standardize request numbers for grouping only.
            df["REQ_NO"] = (
                df["REQ_NO"]
                .astype("string")
                .str.strip()
            )

            valid = df.dropna(
                subset=["REQ_NO"]
            ).copy()

            duplicate_mask = valid.duplicated(
                subset=["REQ_NO"],
                keep=False
            )

            duplicates = valid[
                duplicate_mask
            ].copy()

            if duplicates.empty:
                print("No duplicate records found.")
                return

            # Compare all selected fields except SOURCE.
            # SOURCE is excluded because the same request
            # may be logged through multiple channels.
            comparison_columns = [
                "RAISED_ON",
                "COMPLETED_ON",
                "CATEGORY",
                "SITE",
                "STATUS",
                "PRIORITY"
            ]

            # Normalize whitespace and case for comparison.
            for col in comparison_columns:
                duplicates[col] = (
                    duplicates[col]
                    .astype("string")
                    .str.strip()
                    .str.upper()
                )

            grouped = duplicates.groupby(
                "REQ_NO",
                dropna=False
            )

            results = []

            for _, group in grouped:

                if len(group) < 2:
                    continue

                # Compare business fields.
                unique_versions = group[
                    comparison_columns
                ].drop_duplicates()

                if len(unique_versions) == 1:
                    classification = "MATCH"
                else:
                    classification = "DIFFERENT"

                results.append({
                    "row_count": len(group),
                    "source_count": group["SOURCE"].nunique(),
                    "classification": classification
                })

            result_df = pd.DataFrame(results)

            exact_matches = result_df[
                result_df["classification"] == "MATCH"
            ]

            different_records = result_df[
                result_df["classification"] == "DIFFERENT"
            ]

            print("\nDUPLICATE RECORD COMPARISON")
            print("=" * 65)

            print(
                f"Duplicate request groups: {len(result_df)}"
            )

            print(
                f"Groups with matching details: "
                f"{len(exact_matches)}"
            )

            print(
                f"Groups with different details: "
                f"{len(different_records)}"
            )

            print("\nSOURCE CHANNEL ANALYSIS")
            print("-" * 65)

            print(
                "Matching groups across multiple channels:",
                len(
                    exact_matches[
                        exact_matches["source_count"] > 1
                    ]
                )
            )

            print(
                "Different groups across multiple channels:",
                len(
                    different_records[
                        different_records["source_count"] > 1
                    ]
                )
            )

            print("\nDUPLICATE GROUP SIZE")
            print("-" * 65)

            print(
                result_df["row_count"]
                .value_counts()
                .sort_index()
                .to_string()
            )

            print("\nCOMPARISON COMPLETED")
            print(
                "No raw records were modified or deleted."
            )

        except Exception as e:
            print(f"Comparison error: {e}")

    def run(self):
        try:
            df = self.load_request_files()

            if df is not None:
                self.compare_duplicates(df)

        except Exception as e:
            print(f"Pipeline error: {e}")


if __name__ == "__main__":
    comparator = CivicPulseDuplicateRecordComparator()
    comparator.run()
