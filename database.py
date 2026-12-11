import mysql.connector

from config import settings


def get_db_connection():
    return mysql.connector.connect(
        host=settings.db_host,
        port=settings.db_port,
        database=settings.db_name,
        user=settings.db_user,
        password=settings.db_password
    )


def test_database_connection():
    connection = get_db_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT
                id,
                username,
                first_name,
                last_name,
                role,
                school_id,
                grade
            FROM users
            WHERE role = 'STUDENT'
            LIMIT 5
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()

def get_quiz_results():
    connection = get_db_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT
                sqr.id AS result_id,
                sqr.quiz_id,
                sqr.student_id,
                sqr.score,
                sqr.total_questions,
                sqr.completed_at,

                u.first_name,
                u.last_name,
                u.school_id,
                u.grade,

                q.title AS quiz_title

            FROM student_quiz_results sqr

            INNER JOIN quizzes q
                ON q.id = sqr.quiz_id

            INNER JOIN users u
                ON u.id = sqr.student_id

            WHERE u.role = 'student'
              AND sqr.total_questions > 0

            ORDER BY sqr.completed_at DESC
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()

def inspect_result_records():
    connection = get_db_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT
                sqr.id AS result_id,
                sqr.quiz_id,
                sqr.student_id,
                sqr.score,
                sqr.total_questions,
                sqr.completed_at,
                q.title AS quiz_title
            FROM student_quiz_results sqr
            LEFT JOIN quizzes q
                ON q.id = sqr.quiz_id
            ORDER BY sqr.completed_at DESC
            LIMIT 50
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()