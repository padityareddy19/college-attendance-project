import getpass

import mysql.connector


def main():
    password = getpass.getpass("Enter your MySQL password: ")

    connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=password,
    database="college_attendance",
)

    if connection.is_connected():
        print("MySQL connection successful")

    connection.close()


if __name__ == "__main__":
    main()