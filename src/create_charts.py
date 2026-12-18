from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


STATUS_ORDER = ["Safe", "Condonation", "Detained"]
STATUS_COLORS = {
    "Safe": "green",
    "Condonation": "orange",
    "Detained": "red",
}


def create_chart(csv_file, output_folder):
    report_df = pd.read_csv(csv_file)

    course_name = csv_file.stem.replace("_attendance", "").upper()

    status_counts = (
        report_df["status"]
        .value_counts()
        .reindex(STATUS_ORDER, fill_value=0)
    )

    figure, axes = plt.subplots(1, 2, figsize=(13, 5))

    axes[0].hist(
        report_df["attendance_percentage"],
        bins=10,
        color="steelblue",
        edgecolor="black",
    )

    axes[0].set_title(f"{course_name} Attendance Distribution")
    axes[0].set_xlabel("Attendance Percentage")
    axes[0].set_ylabel("Number of Students")
    axes[0].set_xlim(0, 100)

    axes[1].bar(
        status_counts.index,
        status_counts.values,
        color=[STATUS_COLORS[status] for status in STATUS_ORDER],
    )

    axes[1].set_title(f"{course_name} Eligibility Breakdown")
    axes[1].set_xlabel("Status")
    axes[1].set_ylabel("Number of Students")

    for index, value in enumerate(status_counts.values):
        axes[1].text(index, value + 0.5, str(value), ha="center")

    figure.suptitle("College Attendance Report")
    figure.tight_layout()

    output_file = output_folder / f"{csv_file.stem}.png"
    figure.savefig(output_file, dpi=150)
    plt.close(figure)

    print(f"Created {output_file}")


def main():
    csv_folder = Path("output/csv")
    chart_folder = Path("output/charts")

    chart_folder.mkdir(parents=True, exist_ok=True)

    for csv_file in csv_folder.glob("*.csv"):
        create_chart(csv_file, chart_folder)

    print("All charts created successfully.")


if __name__ == "__main__":
    main()