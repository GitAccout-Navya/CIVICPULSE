
from pathlib import Path
import pandas as pd


class CivicPulseMonthDistribution:

    def __init__(self):
        try:
            self.raw_folder = Path("data/raw")
        except Exception as e:
            print(f"Initialization error: {e}")

    def inspect_distribution(self):
        try:
            frames = []

            for file in sorted(
                self.raw_folder.glob("AEFS_requests_*.csv")
            ):
                if file.name.endswith("_targets.csv"):
                    continue

                df = pd.read_csv(
                    file,
                    usecols=["RAISED_ON"]
                )

                df["SOURCE_FILE"] = file.stem.replace(
                    "AEFS_requests_", ""
                )

                df["RAISED_DATE"] = pd.to_datetime(
                    df["RAISED_ON"],
                    format="mixed",
                    dayfirst=True,
                    errors="coerce"
                )

                df["ACTUAL_MONTH"] = (
                    df["RAISED_DATE"].dt.strftime("%Y-%m")
                )

                frames.append(
                    df[["SOURCE_FILE", "ACTUAL_MONTH"]]
                )

            combined = pd.concat(
                frames,
                ignore_index=True
            )

            summary = pd.crosstab(
                combined["SOURCE_FILE"],
                combined["ACTUAL_MONTH"],
                margins=True
            )

            print("\nMONTHLY REQUEST DISTRIBUTION")
            print("=" * 90)
            print(summary.to_string())

        except Exception as e:
            print(f"Distribution error: {e}")


if __name__ == "__main__":
    inspector = CivicPulseMonthDistribution()
    inspector.inspect_distribution()
