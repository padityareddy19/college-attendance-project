CREATE DATABASE IF NOT EXISTS college_attendance;

USE college_attendance;

CREATE TABLE IF NOT EXISTS students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    roll_number VARCHAR(20) NOT NULL UNIQUE,
    student_name VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS courses (
    course_id INT AUTO_INCREMENT PRIMARY KEY,
    course_code VARCHAR(20) NOT NULL UNIQUE,
    course_name VARCHAR(100) NOT NULL,
    course_type ENUM('THEORY', 'LAB') NOT NULL,
    planned_classes INT NOT NULL
);

CREATE TABLE IF NOT EXISTS class_sessions (
    session_id INT AUTO_INCREMENT PRIMARY KEY,
    course_id INT NOT NULL,
    session_date DATE NOT NULL,
    period_number TINYINT NOT NULL,

    CONSTRAINT fk_sessions_course
        FOREIGN KEY (course_id)
        REFERENCES courses(course_id)
        ON DELETE CASCADE,

    UNIQUE (course_id, session_date, period_number)
);

CREATE TABLE IF NOT EXISTS attendance (
    attendance_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    session_id INT NOT NULL,
    attended BOOLEAN NOT NULL,

    CONSTRAINT fk_attendance_student
        FOREIGN KEY (student_id)
        REFERENCES students(student_id)
        ON DELETE CASCADE,

    CONSTRAINT fk_attendance_session
        FOREIGN KEY (session_id)
        REFERENCES class_sessions(session_id)
        ON DELETE CASCADE,

    UNIQUE (student_id, session_id)
);

INSERT INTO courses
    (course_code, course_name, course_type, planned_classes)
VALUES
    ('COA', 'COA', 'THEORY', 60),
    ('PSQT', 'PSQT', 'THEORY', 60),
    ('DMS', 'DMS', 'THEORY', 60),
    ('JAVA', 'Java', 'THEORY', 60),
    ('OS', 'OS', 'THEORY', 60),
    ('COA_LAB', 'COA Lab', 'LAB', 50),
    ('OS_LAB', 'OS Lab', 'LAB', 50),
    ('JAVA_LAB', 'Java Lab', 'LAB', 50)
ON DUPLICATE KEY UPDATE
    course_name = VALUES(course_name),
    course_type = VALUES(course_type),
    planned_classes = VALUES(planned_classes);