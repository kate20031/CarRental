from src.core.auth.sessionManager import session_manager


class AuthMiddleware:
    def __init__(self, session_manager):
        self.session_manager = session_manager

    def handle(self, request: dict):
        path = request.get("path")

        if path == "/login":
            return None

        user = self.session_manager.get_user_from_request(
            request.get("headers", {})
        )

        if not user:
            return {
                "status": 302,
                "headers": {
                    "Location": "/login"
                },
                "body": ""
            }

        request["user"] = user
        return None