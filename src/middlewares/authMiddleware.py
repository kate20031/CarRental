from src.services.authService import AuthService


class AuthMiddleware:
    def __init__(self):
        self.auth_service = AuthService()

    def handle(self, request: dict):
        cookies = request.get("cookies", {})
        session_id = cookies.get("session_id")

        request["user"] = None

        if not session_id:
            return None

        user = self.auth_service.get_user_by_session(session_id)
        request["user"] = user

        return None