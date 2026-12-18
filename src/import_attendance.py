import getpass
from pathlib import Path

import mysql.connector
import pandas as pd


EXCEL_PATH = Path("data/raw/attendance_master.xlsx")


def main():
    password = getpass.getpass("Enter your MySQL password: ")

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=password,
        database="college_attendance",
    )

    cursor = connection.cursor(dictionary=True)

    attendance_df = pd.read_excel(EXCEL_PATH)

    print(f"Read {len(attendance_df)} attendance rows from Excel.")

    cursor.execute("SELECT student_id, roll_number FROM students")
    student_map = {
        row["roll_number"]: row["student_id"]
        for row in cursor.fetchall()
    }

    cursor.execute("SELECT course_id, course_code FROM courses")
    course_map = {
        row["course_code"]: row["course_id"]
        for row in cursor.fetchall()
    }

    session_map = {}

    session_sql = """
        INSERT INTO class_sessions
            (course_id, session_date, period_number)
        VALUES
            (%s, %s, %s)
        ON DUPLICATE KEY UPDATE
            session_id = LAST_INSERT_ID(session_id)
    """

    attendance_sql = """
        INSERT INTO attendance
            (student_id, session_id, attended)
        VALUES
            (%s, %s, %s)
        ON DUPLICATE KEY UPDATE
            attended = VALUES(attended)
    """

    for row_number, row in attendance_df.iterrows():
        roll_number = str(row["roll_number"])
        course_code = str(row["course_code"])
        class_date = pd.to_datetime(row["class_date"]).date()
        period_number = int(row["period_number"])
        attended = int(row["attended"])

        if roll_number not in student_map:
            raise ValueError(f"Student not found: {roll_number}")

        if course_code not in course_map:                                                                                                                                                                                                   
            raise ValueError(f"Course not found: {course_code}")

        student_id = student_map[roll_number]
        course_id = course_map[course_code]

        session_key = (course_id, class_date, period_number)

        if session_key not in session_map:
            cursor.execute(
                session_sql,
                (course_id, class_date, period_number),
            )
            session_map[session_key] = cursor.lastrowid

        session_id = session_map[session_key]

        cursor.execute(
            attendance_sql,
            (student_id, session_id, attended),
        )

        if (row_number + 1) % 1000 == 0:
            print(f"Processed {row_number + 1} rows...")

    connection.commit()

    cursor.close()
    connection.close()

    print("Excel attendance imported successfully.")


if __name__ == "__main__":
    main()