from src.core.utils.responseHelper import ResponseHelper


class GuardMiddleware:
    def handle(self, request: dict):
        user = request.get("user")

        if not user:
            return ResponseHelper.redirect("/login")

        return None