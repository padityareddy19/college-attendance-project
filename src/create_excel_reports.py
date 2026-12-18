from pathlib import Path

import pandas as pd
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo


def format_worksheet(worksheet):
    header_fill = PatternFill("solid", fgColor="1F4E78")

    for cell in worksheet[1]:
        cell.fill = header_fill
        cell.font = Font(color="FFFFFF", bold=True)
        cell.alignment = Alignment(horizontal="center")

    for row in worksheet.iter_rows():
        for cell in row:
            cell.alignment = Alignment(vertical="center")

    worksheet.freeze_panes = "A2"
    worksheet.auto_filter.ref = worksheet.dimensions

    column_widths = {
        "A": 18,
        "B": 22,
        "C": 16,
        "D": 15,
        "E": 18,
        "F": 24,
        "G": 16,
    }

    for column, width in column_widths.items():
        worksheet.column_dimensions[column].width = width

    percentage_column = None

    for cell in worksheet[1]:
        if cell.value == "attendance_percentage":
            percentage_column = cell.column_letter

    if percentage_column:
        for cell in worksheet[percentage_column][1:]:
            cell.number_format = "0.00"

    table = Table(
        displayName="AttendanceReport",
        ref=worksheet.dimensions,
    )

    table_style = TableStyleInfo(
        name="TableStyleMedium2",
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=False,
    )

    table.tableStyleInfo = table_style
    worksheet.add_table(table)


def main():
    csv_folder = Path("output/csv")
    excel_folder = Path("output/excel")

    excel_folder.mkdir(parents=True, exist_ok=True)

    csv_files = list(csv_folder.glob("*.csv"))

    for csv_file in csv_files:
        report_df = pd.read_csv(csv_file)

        excel_file = excel_folder / f"{csv_file.stem}.xlsx"

        with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
            report_df.to_excel(
                writer,
                index=False,
                sheet_name="Attendance",
            )

            worksheet = writer.book["Attendance"]
            format_worksheet(worksheet)

        print(f"Created {excel_file}")

    print("All Excel reports created successfully.")


if __name__ == "__main__":
    main()