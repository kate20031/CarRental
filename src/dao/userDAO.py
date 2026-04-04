from src.dao.baseDAO import BaseDAO


class UserDAO(BaseDAO):

    def get_all(self):
        query = """
            SELECT id, username, password_hash, full_name, role, created_at
            FROM users
            ORDER BY id
        """
        return self.fetch_all(query)

    def get_by_id(self, user_id: int):
        query = """
            SELECT id, username, password_hash, full_name, role, created_at
            FROM users
            WHERE id = %s
        """
        return self.fetch_one(query, (user_id,))

    def get_by_username(self, username: str):
        query = """
            SELECT id, username, password_hash, full_name, role, created_at
            FROM users
            WHERE username = %s
        """
        return self.fetch_one(query, (username,))

    def create(self, username: str, password_hash: str, full_name: str, role: str):
        query = """
            INSERT INTO users (username, password_hash, full_name, role)
            VALUES (%s, %s, %s, %s)
            RETURNING id, username, full_name, role, created_at
        """
        return self.fetch_one(query, (username, password_hash, full_name, role))

    def update(self, user_id: int, full_name: str, role: str):
        query = """
            UPDATE users
            SET full_name = %s,
                role = %s
            WHERE id = %s
        """
        return self.execute(query, (full_name, role, user_id))

    def update_password(self, user_id: int, password_hash: str):
        query = """
            UPDATE users
            SET password_hash = %s
            WHERE id = %s
        """
        return self.execute(query, (password_hash, user_id))

    def delete(self, user_id: int):
        query = """
            DELETE FROM users
            WHERE id = %s
        """
        return self.execute(query, (user_id,))