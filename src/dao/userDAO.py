import psycopg2

conn = psycopg2.connect(
    dbname="labdb",
    user="postgres",
    password="1234",
    host="localhost"
)

def get_all_users():
    cur = conn.cursor()
    cur.execute("SELECT * FROM users")
    return cur.fetchall()


def create_user_db(name):
    cur = conn.cursor()
    cur.execute("INSERT INTO users(name) VALUES(%s)", (name,))
    conn.commit()