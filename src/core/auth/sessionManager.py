import uuid
from datetime import datetime, timedelta


class SessionManager:
    def __init__(self):
        self.sessions = {}  # session_id -> {user, expires_at}
        self.session_lifetime = timedelta(hours=2)

    def create_session(self, user):
        session_id = str(uuid.uuid4())

        self.sessions[session_id] = {
            "user": user,
            "expires_at": datetime.now() + self.session_lifetime
        }

        return session_id

    def get_user(self, session_id):
        session = self.sessions.get(session_id)

        if not session:
            return None

        # перевірка часу життя сесії
        if session["expires_at"] < datetime.now():
            self.destroy_session(session_id)
            return None

        return session["user"]

    def destroy_session(self, session_id):
        if session_id in self.sessions:
            del self.sessions[session_id]


# singleton
session_manager = SessionManager()