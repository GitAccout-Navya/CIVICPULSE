
from pathlib import Path
import pandas as pd


class CivicPulseMonthInspector:

    def __init__(self):
        try:
            self.raw_folder = Path("data/raw")
        except Exception as e:
            print(f"Initialization error: {e}")

    def inspect_months(self):
        try:
            files = sorted(
                self.raw_folder.glob("AEFS_requests_*.csv")
            )

            for file in files:

                if file.name.endswith("_targets.csv"):
                    continue

                df = pd.read_csv(
                    file,
                    usecols=["RAISED_ON"]
                )

                dates = pd.to_datetime(
                    df["RAISED_ON"],
                    format="mixed",
                    dayfirst=True,
                    errors="coerce"
                )

                file_month = file.stem.replace(
                    "AEFS_requests_", ""
                ).replace("_", "-")

                expected_month = pd.Period(
                    file_month,
                    freq="M"
                )

                actual_months = dates.dt.to_period("M")

                mismatch = actual_months[
                    actual_months != expected_month
                ]

                print("\n" + "=" * 60)
                print(f"FILE: {file.name}")
                print(f"Expected month: {expected_month}")
                print("Actual months among mismatched records:")

                if mismatch.empty:
                    print("No mismatches")
                else:
                    print(
                        mismatch.value_counts()
                        .sort_index()
                        .to_string()
                    )

        except Exception as e:
            print(f"Month inspection error: {e}")


if __name__ == "__main__":
    inspector = CivicPulseMonthInspector()
    inspector.inspect_months()
