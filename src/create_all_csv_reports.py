import getpass
from pathlib import Path

import mysql.connector
import pandas as pd


COURSE_CODES = [
    "COA",
    "PSQT",
    "DMS",
    "JAVA",
    "OS",
    "COA_LAB",
    "OS_LAB",
    "JAVA_LAB",
]


COURSE_QUERY = """
SELECT
    s.roll_number,
    s.student_name,
    c.course_code,
    COUNT(*) AS classes_held,
    SUM(a.attended) AS classes_attended,
    ROUND(SUM(a.attended) / COUNT(*) * 100, 2)
        AS attendance_percentage,

    CASE
        WHEN SUM(a.attended) / COUNT(*) >= 0.75
            THEN 'Safe'
        WHEN SUM(a.attended) / COUNT(*) >= 0.65
            THEN 'Condonation'
        ELSE 'Detained'
    END AS status

FROM attendance a
JOIN students s
    ON a.student_id = s.student_id
JOIN class_sessions cs
    ON a.session_id = cs.session_id
JOIN courses c
    ON cs.course_id = c.course_id

WHERE c.course_code = %s

GROUP BY
    s.roll_number,
    s.student_name,
    c.course_code

ORDER BY s.roll_number;
"""


TOTAL_QUERY = """
SELECT
    s.roll_number,
    s.student_name,
    'TOTAL' AS course_code,
    COUNT(*) AS classes_held,
    SUM(a.attended) AS classes_attended,
    ROUND(SUM(a.attended) / COUNT(*) * 100, 2)
        AS attendance_percentage,

    CASE
        WHEN SUM(a.attended) / COUNT(*) >= 0.75
            THEN 'Safe'
        WHEN SUM(a.attended) / COUNT(*) >= 0.65
            THEN 'Condonation'
        ELSE 'Detained'
    END AS status

FROM attendance a
JOIN students s
    ON a.student_id = s.student_id

GROUP BY
    s.roll_number,
    s.student_name

ORDER BY s.roll_number;
"""


def save_report(cursor, query, parameters, output_path):
    cursor.execute(query, parameters)
    rows = cursor.fetchall()

    report_df = pd.DataFrame(rows)
    report_df.to_csv(output_path, index=False)

    print(f"Created {output_path}")


def main():
    password = getpass.getpass("Enter your MySQL password: ")

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=password,
        database="college_attendance",
    )

    cursor = connection.cursor(dictionary=True)

    output_folder = Path("output/csv")
    output_folder.mkdir(parents=True, exist_ok=True)

    for course_code in COURSE_CODES:
        file_name = f"{course_code.lower()}_attendance.csv"
        output_path = output_folder / file_name

        save_report(
            cursor,
            COURSE_QUERY,
            (course_code,),
            output_path,
        )

    save_report(
        cursor,
        TOTAL_QUERY,
        (),
        output_folder / "consolidated_attendance.csv",
    )

    cursor.close()
    connection.close()

    print("All CSV reports created successfully.")


if __name__ == "__main__":
    main()