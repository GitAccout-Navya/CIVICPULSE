
from pathlib import Path
import pandas as pd


class CivicPulseTimestampValidator:

    def __init__(self):
        try:
            self.raw_folder = Path("data/raw")
        except Exception as e:
            print(f"Initialization error: {e}")

    def parse_dates(self, series):
        try:
            return pd.to_datetime(
                series,
                format="mixed",
                dayfirst=True,
                errors="coerce"
            )
        except Exception as e:
            print(f"Date parsing error: {e}")
            return pd.Series(pd.NaT, index=series.index)

    def validate_files(self):
        try:
            files = sorted(
                self.raw_folder.glob("AEFS_requests_*.csv")
            )

            print("\nCIVICPULSE TIMESTAMP VALIDATION")
            print("=" * 65)

            total_invalid_raised = 0
            total_invalid_completed = 0
            total_earlier_completion = 0
            total_month_mismatch = 0

            for file in files:

                if file.name.endswith("_targets.csv"):
                    continue

                df = pd.read_csv(
                    file,
                    usecols=["RAISED_ON", "COMPLETED_ON"]
                )

                raised = self.parse_dates(df["RAISED_ON"])
                completed = self.parse_dates(df["COMPLETED_ON"])

                invalid_raised = (
                    df["RAISED_ON"].notna() & raised.isna()
                ).sum()

                invalid_completed = (
                    df["COMPLETED_ON"].notna() & completed.isna()
                ).sum()

                earlier = (
                    raised.notna()
                    & completed.notna()
                    & (completed < raised)
                ).sum()

                file_month = file.stem.replace(
                    "AEFS_requests_", ""
                )

                expected_month = pd.Period(
                    file_month.replace("_", "-"),
                    freq="M"
                )

                mismatch = (
                    raised.notna()
                    & (raised.dt.to_period("M") != expected_month)
                ).sum()

                total_invalid_raised += invalid_raised
                total_invalid_completed += invalid_completed
                total_earlier_completion += earlier
                total_month_mismatch += mismatch

                print(f"\nFile: {file.name}")
                print(f"Invalid raised timestamps: {invalid_raised}")
                print(f"Invalid completion timestamps: {invalid_completed}")
                print(f"Completion before raised: {earlier}")
                print(f"Raised month differs from filename: {mismatch}")

            print("\n" + "=" * 65)
            print("OVERALL TOTALS")
            print("=" * 65)
            print(f"Invalid raised timestamps: {total_invalid_raised}")
            print(f"Invalid completion timestamps: {total_invalid_completed}")
            print(f"Completion before raised: {total_earlier_completion}")
            print(f"Raised month mismatches: {total_month_mismatch}")

        except Exception as e:
            print(f"Validation error: {e}")


if __name__ == "__main__":
    validator = CivicPulseTimestampValidator()
    validator.validate_files()
