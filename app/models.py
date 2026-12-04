
import sqlite3
from pathlib import Path

DATABASE = Path(__file__).parent / "students.db"


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            course TEXT NOT NULL,
            year INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def get_all_students():
    conn = get_db_connection()
    students = conn.execute(
        "SELECT * FROM students ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return students


def get_student(student_id):
    conn = get_db_connection()
    student = conn.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()
    conn.close()
    return student


def add_student(name, email, course, year):
    conn = get_db_connection()
    conn.execute(
        "INSERT INTO students (name, email, course, year) VALUES (?, ?, ?, ?)",
        (name, email, course, year)
    )
    conn.commit()
    conn.close()


def update_student(student_id, name, email, course, year):
    conn = get_db_connection()
    conn.execute(
        """
        UPDATE students
        SET name = ?, email = ?, course = ?, year = ?
        WHERE id = ?
        """,
        (name, email, course, year, student_id)
    )
    conn.commit()
    conn.close()


def delete_student(student_id):
    conn = get_db_connection()
    conn.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )
    conn.commit()
    conn.close()
