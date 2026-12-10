
from pathlib import Path
import pandas as pd


class CategoryConflictInspector:

    def __init__(self):
        try:
            self.raw_folder = Path("data/raw")
        except Exception as e:
            print(f"Initialization error: {e}")

    def load_data(self):
        try:
            files = sorted(
                self.raw_folder.glob("AEFS_requests_20*.csv")
            )

            frames = []

            for file in files:
                df = pd.read_csv(
                    file,
                    usecols=["REQ_NO", "CATEGORY", "SOURCE"]
                )
                frames.append(df)

            if not frames:
                raise FileNotFoundError(
                    "No monthly request files found."
                )

            return pd.concat(
                frames,
                ignore_index=True
            )

        except Exception as e:
            print(f"Loading error: {e}")
            return None

    def inspect_conflicts(self, df):
        try:
            if df is None:
                return

            df["REQ_NO"] = (
                df["REQ_NO"]
                .astype("string")
                .str.strip()
            )

            df["CATEGORY"] = (
                df["CATEGORY"]
                .astype("string")
                .str.strip()
                .str.upper()
            )

            df["SOURCE"] = (
                df["SOURCE"]
                .astype("string")
                .str.strip()
                .str.upper()
            )

            valid = df.dropna(
                subset=["REQ_NO"]
            )

            duplicate_rows = valid[
                valid.duplicated(
                    subset=["REQ_NO"],
                    keep=False
                )
            ]

            conflict_patterns = []
            source_patterns = []

            for _, group in duplicate_rows.groupby("REQ_NO"):

                categories = sorted(
                    group["CATEGORY"].dropna().unique()
                )

                if len(categories) > 1:

                    conflict_patterns.append(
                        " <> ".join(categories)
                    )

                    sources = sorted(
                        group["SOURCE"].dropna().unique()
                    )

                    source_patterns.append(
                        " + ".join(sources)
                    )

            print("\nCATEGORY CONFLICT INSPECTION")
            print("=" * 65)

            print(
                f"Conflicting duplicate groups: "
                f"{len(conflict_patterns)}"
            )

            print("\nCATEGORY COMBINATION COUNTS")
            print("-" * 65)

            category_counts = (
                pd.Series(conflict_patterns)
                .value_counts()
            )

            print(category_counts.to_string())

            print("\nSOURCE COMBINATION COUNTS")
            print("-" * 65)

            source_counts = (
                pd.Series(source_patterns)
                .value_counts()
            )

            print(source_counts.to_string())

            print("\nInspection completed.")
            print("No request IDs or personal details displayed.")

        except Exception as e:
            print(f"Inspection error: {e}")

    def run(self):
        try:
            df = self.load_data()

            if df is not None:
                self.inspect_conflicts(df)

        except Exception as e:
            print(f"Execution error: {e}")


if __name__ == "__main__":
    inspector = CategoryConflictInspector()
    inspector.run()
