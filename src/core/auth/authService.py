import hashlib
from src.dao.userDAO import UserDAO
from src.core.auth.sessionManager import session_manager


class AuthService:

    def __init__(self):
        self.user_dao = UserDAO()

    def register(self, username, password, passport_data, full_name):
        password_hash = hashlib.sha256(password.encode()).hexdigest()

        query = """
                INSERT INTO users (username, password_hash, role, passport_data, full_name)
                VALUES (%s, %s, 'client', %s, %s) \
                """

        self.user_dao.execute(query, (
            username,
            password_hash,
            passport_data,
            full_name
        ))

    def hash_password(self, password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()

    def authenticate(self, username: str, password: str):
        print("AUTH FUNCTION CALLED")
        username = username.strip()
        password = password.strip()

        user = self.user_dao.get_by_username(username)

        print("USERNAME:", username)
        print("PASSWORD:", password)
        print("USER FROM DB:", user)

        if not user:
            return None

        password_hash = self.hash_password(password)

        print("INPUT HASH:", password_hash)
        print("DB HASH:", user["password_hash"])

        if user["password_hash"] != password_hash:
            print(" PASSWORD MISMATCH")
            return None

        print(" LOGIN SUCCESS")
        return user

    def create_session(self, user):
        return session_manager.create_session(user)

    def get_user_by_session(self, session_id):
        return session_manager.get_user(session_id)

    def destroy_session(self, session_id):
        session_manager.destroy_session(session_id)