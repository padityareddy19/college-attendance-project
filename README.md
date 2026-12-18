# College Attendance Management System

A Python and MySQL project for digitizing period-by-period college attendance.

The project processes attendance records for 75 students across 5 theory courses and 3 laboratory courses.

## Courses

### Theory

- COA
- PSQT
- DMS
- Java
- OS

### Labs

- COA Lab
- OS Lab
- Java Lab

## Attendance Rules

| Attendance | Status |
|---|---|
| 75% or above | Safe |
| 65% to 74.99% | Condonation |
| Below 65% | Detained |

## Project Features

- Stores students and courses in MySQL
- Reads combined attendance data from Excel
- Imports attendance into MySQL
- Calculates attendance statistics
- Creates course-wise reports
- Creates a consolidated semester report
- Exports CSV, JSON, Excel, and PNG chart files

## Folder Structure

```text
college-attendance-project/
├── data/
│   └── raw/
├── output/
│   ├── charts/
│   ├── csv/
│   ├── excel/
│   └── json/
├── sql/
│   ├── schema.sql
│   └── seed_data.sql
├── src/
│   ├── import_attendance.py
│   ├── create_all_csv_reports.py
│   ├── create_json_reports.py
│   ├── create_excel_reports.py
│   └── create_charts.py
├── .gitignore
└── README.md