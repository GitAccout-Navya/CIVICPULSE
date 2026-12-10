
from pathlib import Path
import pandas as pd


class CivicPulseDateInspector:

    def __init__(self):
        self.raw_folder = Path("data/raw")

    def classify_dates(self, series):
        try:
            values = series.dropna().astype(str).str.strip()
            values = values[values != ""]

            patterns = {
                "ISO format": r"^\d{4}-\d{2}-\d{2}T",
                "DD-MM-YYYY": r"^\d{2}-\d{2}-\d{4}",
                "DD/MM/YY": r"^\d{2}/\d{2}/\d{2}",
                "DD/MM/YYYY": r"^\d{2}/\d{2}/\d{4}",
            }

            counts = {}

            for name, pattern in patterns.items():
                counts[name] = int(
                    values.str.match(pattern).sum()
                )

            recognized = sum(counts.values())
            counts["Other formats"] = len(values) - recognized
            counts["Blank values"] = int(series.isna().sum())

            return counts

        except Exception as e:
            print(f"Date classification error: {e}")
            return {}

    def inspect_dates(self):
        try:
            files = sorted(
                self.raw_folder.glob("AEFS_requests_*.csv")
            )

            print("\nCIVICPULSE DATE FORMAT INSPECTION")
            print("=" * 65)

            for file in files:

                if file.name.endswith("_targets.csv"):
                    continue

                df = pd.read_csv(
                    file,
                    usecols=["RAISED_ON", "COMPLETED_ON"]
                )

                print(f"\nFile: {file.name}")

                for column in ["RAISED_ON", "COMPLETED_ON"]:
                    print(f"\n{column}:")

                    counts = self.classify_dates(df[column])

                    for format_name, count in counts.items():
                        print(f"{format_name}: {count}")

        except Exception as e:
            print(f"Error during date inspection: {e}")


if __name__ == "__main__":
    inspector = CivicPulseDateInspector()
    inspector.inspect_dates()
