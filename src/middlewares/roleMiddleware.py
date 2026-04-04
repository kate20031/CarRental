from src.core.utils.responseHelper import ResponseHelper


class RoleMiddleware:
    def __init__(self, required_role: str):
        self.required_role = required_role

    def handle(self, request: dict):
        user = request.get("user")

        if not user:
            return ResponseHelper.redirect("/login")

        if user.get("role") != self.required_role:
            return ResponseHelper.error("Access denied", 403)

        return None