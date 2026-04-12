class RoleMiddleware:
    def __init__(self, required_role: str):
        self.required_role = required_role

    def handle(self, request: dict):
        user = request.get("user") or request.get("session")

        if not user:
            return {
                "status": 302,
                "headers": {
                    "Location": "/login"
                },
                "body": ""
            }

        if user.get("role") != self.required_role:
            redirect_to = "/admin/dashboard" if user.get("role") == "admin" else "/client/dashboard"
            return {
                "status": 302,
                "headers": {
                    "Location": redirect_to
                },
                "body": ""
            }

        return None