import psycopg2
import psycopg2.extras


class BaseDAO:

    def get_connection(self):
        return psycopg2.connect(
            dbname="car_rental_db",
            user="postgres",
            password="1234",
            host="localhost"
        )

    def fetchall(self, query, params=None):
        conn = self.get_connection()
        cursor = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

        cursor.execute(query, params or ())
        result = cursor.fetchall()

        cursor.close()
        conn.close()
        return result

    def fetchone(self, query, params=None):
        conn = self.get_connection()
        cursor = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

        cursor.execute(query, params or ())
        result = cursor.fetchone()

        cursor.close()
        conn.close()
        return result

    def execute(self, query, params=None):
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute(query, params or ())
        conn.commit()

        cursor.close()
        conn.close()