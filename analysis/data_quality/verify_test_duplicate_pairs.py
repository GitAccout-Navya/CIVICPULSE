
from pathlib import Path
import pandas as pd


class TestDuplicatePairVerifier:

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

    def verify_pairs(self, df):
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

            df = df.dropna(
                subset=["REQ_NO"]
            )

            df["is_test"] = (
                df["CATEGORY"] == "TEST"
            )

            grouped = df.groupby("REQ_NO").agg(
                total_rows=("REQ_NO", "size"),
                test_rows=("is_test", "sum"),
                non_test_rows=(
                    "is_test",
                    lambda x: (~x).sum()
                )
            )

            test_groups = grouped[
                grouped["test_rows"] > 0
            ]

            paired = test_groups[
                test_groups["non_test_rows"] > 0
            ]

            test_only = test_groups[
                test_groups["non_test_rows"] == 0
            ]

            single_pairs = test_groups[
                (test_groups["test_rows"] == 1)
                & (test_groups["non_test_rows"] == 1)
            ]

            multiple_pairs = test_groups[
                (test_groups["test_rows"] > 1)
                | (test_groups["non_test_rows"] > 1)
            ]

            print("\nTEST AND REQUEST PAIR VERIFICATION")
            print("=" * 65)

            print(
                f"Total TEST rows: {int(grouped['test_rows'].sum())}"
            )

            print(
                f"Request groups containing TEST: "
                f"{len(test_groups)}"
            )

            print(
                f"TEST groups with non-TEST counterpart: "
                f"{len(paired)}"
            )

            print(
                f"TEST-only groups: {len(test_only)}"
            )

            print(
                f"Groups with exactly 1 TEST + 1 non-TEST: "
                f"{len(single_pairs)}"
            )

            print(
                f"Groups with multiple TEST or non-TEST rows: "
                f"{len(multiple_pairs)}"
            )

            print("\nVERIFICATION COMPLETED")
            print("No request numbers or personal information displayed.")

        except Exception as e:
            print(f"Verification error: {e}")

    def run(self):
        try:
            df = self.load_data()

            if df is not None:
                self.verify_pairs(df)

        except Exception as e:
            print(f"Execution error: {e}")


if __name__ == "__main__":
    verifier = TestDuplicatePairVerifier()
    verifier.run()
