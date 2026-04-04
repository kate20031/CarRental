import psycopg2
from src.models.userModel import User


def get_connection():
    return psycopg2.connect(
        dbname="labdb",
        user="postgres",
        password="1234",
        host="localhost",
        port="5432"
    )


def get_all_users():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, username FROM users")
    rows = cur.fetchall()

    conn.close()

    return [User(*row) for row in rows]


def create_user_db(username, password):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO users (username, password) VALUES (%s, %s)",
        (username, password)
    )
    conn.commit()
    conn.close()


def get_user_by_credentials(username, password):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT id, username FROM users WHERE username=%s AND password=%s",
        (username, password)
    )

    row = cur.fetchone()
    conn.close()

    return User(*row) if row else None