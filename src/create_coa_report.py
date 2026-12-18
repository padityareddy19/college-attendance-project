import getpass
from pathlib import Path

import mysql.connector
import pandas as pd


QUERY = """
SELECT
    s.roll_number,
    s.student_name,
    c.course_code,
    COUNT(*) AS classes_held,
    SUM(a.attended) AS classes_attended,

    ROUND(
        SUM(a.attended) / COUNT(*) * 100,
        2
    ) AS attendance_percentage,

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


def main():
    password = getpass.getpass("Enter your MySQL password: ")

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=password,
        database="college_attendance",
    )

    cursor = connection.cursor(dictionary=True)

    cursor.execute(QUERY, ("COA",))

    report_rows = cursor.fetchall()
    report_df = pd.DataFrame(report_rows)

    output_path = Path("output/csv/coa_attendance.csv")
    report_df.to_csv(output_path, index=False)

    cursor.close()
    connection.close()

    print(f"Created report with {len(report_df)} students.")
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    main()