from pathlib import Path

import pandas as pd


def main():
    csv_folder = Path("output/csv")
    json_folder = Path("output/json")

    json_folder.mkdir(parents=True, exist_ok=True)

    csv_files = list(csv_folder.glob("*.csv"))

    for csv_file in csv_files:
        report_df = pd.read_csv(csv_file)

        json_file = json_folder / f"{csv_file.stem}.json"

        report_df.to_json(
            json_file,
            orient="records",
            indent=4,
        )

        print(f"Created {json_file}")

    print("All JSON reports created successfully.")


if __name__ == "__main__":
    main()