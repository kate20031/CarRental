import hashlib

from src.dao.userDAO import UserDAO
from src.core.auth.sessionManager import session_manager


class AuthService:
    def __init__(self):
        self.user_dao = UserDAO()

    @staticmethod
    def hash_password(password: str) -> str:
        return hashlib.sha256(password.encode("utf-8")).hexdigest()

    def authenticate(self, username: str, password: str):
        if not username or not password:
            return None

        user = self.user_dao.get_by_username(username)

        if not user:
            return None

        password_hash = self.hash_password(password)

        if user["password_hash"] != password_hash:
            return None

        return user

    def create_session(self, user: dict) -> str:
        return session_manager.create_session(user)

    def get_user_by_session(self, session_id: str):
        return session_manager.get_user(session_id)

    def destroy_session(self, session_id: str):
        session_manager.destroy_session(session_id)