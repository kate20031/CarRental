from src.dao.baseDAO import BaseDAO


class UserDAO(BaseDAO):
    def find_by_username(self, username: str) -> dict | None:
        query = """
                SELECT id, username, password_hash, role, passport_data, full_name
                FROM users
                WHERE username = %s LIMIT 1 \
                """
        return self.fetchone(query, (username,))

    def find_all_admins(self) -> list[dict]:
        query = """
            SELECT id, username, role
            FROM users
            WHERE role = 'admin'
            ORDER BY id ASC
        """
        return self.fetchall(query)

    def find_all_customers(self) -> list[dict]:
        query = """
            SELECT id, username, role
            FROM users
            WHERE role = 'customer'
            ORDER BY id ASC
        """
        return self.fetchall(query)

    def create_user(self, username, password_hash, role, passport_data, full_name):
        query = """
                INSERT INTO users (username, password_hash, role, passport_data, full_name)
                VALUES (%s, %s, %s, %s, %s) \
                """
        self.execute(query, (username, password_hash, role, passport_data, full_name))

    def get_by_id(self, user_id):
        query = "SELECT * FROM users WHERE id = %s"
        return self.fetchone(query, (user_id,))