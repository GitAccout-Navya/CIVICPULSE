
from pathlib import Path
import pandas as pd


class CivicPulseValueInspector:

    def __init__(self):
        self.raw_folder = Path("data/raw")

    def inspect_values(self):
        try:
            files = sorted(
                self.raw_folder.glob("AEFS_requests_*.csv")
            )

            dataframes = []

            for file in files:
                if file.name.endswith("_targets.csv"):
                    continue

                df = pd.read_csv(file)

                # Load only non-personal analytical columns
                safe_columns = [
                    "CATEGORY",
                    "STATUS",
                    "SOURCE",
                    "PRIORITY"
                ]

                dataframes.append(df[safe_columns])

            combined = pd.concat(
                dataframes,
                ignore_index=True
            )

            for column in [
                "STATUS",
                "PRIORITY",
                "SOURCE",
                "CATEGORY"
            ]:
                print("\n" + "=" * 60)
                print(f"{column} VALUES")
                print("=" * 60)

                values = (
                    combined[column]
                    .astype("string")
                    .str.strip()
                    .replace("", pd.NA)
                )

                print(values.value_counts(dropna=False).to_string())

        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    inspector = CivicPulseValueInspector()
    inspector.inspect_values()
