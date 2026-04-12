import secrets
import time
from http.cookies import SimpleCookie


class SessionManager:
    def __init__(self, ttl_seconds: int = 60 * 60 * 8):
        self.sessions = {}
        self.ttl_seconds = ttl_seconds

    def create_session(self, user: dict) -> str:
        session_id = secrets.token_hex(32)
        self.sessions[session_id] = {
            "user": user,
            "created_at": time.time(),
            "expires_at": time.time() + self.ttl_seconds,
        }
        return session_id

    def get_session_id_from_cookie_header(self, cookie_header: str | None) -> str | None:
        if not cookie_header:
            return None

        cookie = SimpleCookie()
        cookie.load(cookie_header)

        if "session_id" not in cookie:
            return None

        return cookie["session_id"].value

    def get_user_from_request(self, headers: dict) -> dict | None:
        cookie_header = headers.get("Cookie") or headers.get("cookie")
        session_id = self.get_session_id_from_cookie_header(cookie_header)

        if not session_id:
            return None

        session_data = self.sessions.get(session_id)
        if not session_data:
            return None

        if session_data["expires_at"] < time.time():
            self.sessions.pop(session_id, None)
            return None

        return session_data["user"]

    def destroy_session(self, headers: dict) -> None:
        cookie_header = headers.get("Cookie") or headers.get("cookie")
        session_id = self.get_session_id_from_cookie_header(cookie_header)

        if session_id:
            self.sessions.pop(session_id, None)

    def build_set_cookie_header(self, session_id: str) -> tuple[str, str]:
        return (
            "Set-Cookie",
            f"session_id={session_id}; Path=/; HttpOnly; SameSite=Lax"
        )

    def build_delete_cookie_header(self) -> tuple[str, str]:
        return (
            "Set-Cookie",
            "session_id=; Path=/; HttpOnly; SameSite=Lax; Max-Age=0"
        )

session_manager = SessionManager()