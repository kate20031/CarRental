from src.core.mvc.controllerBase import ControllerBase
from src.services.authService import AuthService
from src.core.logger.logger import logger


class AuthController(ControllerBase):

    def __init__(self):
        super().__init__()
        self.auth_service = AuthService()

    def login_page(self, request):
        return self.render("auth/login.html")

    def login(self, request):
        data = request.get("data", {})
        username = data.get("username")
        password = data.get("password")

        user = self.auth_service.authenticate(username, password)

        if not user:
            logger.warning(f"Failed login attempt for username: {username}")
            return self.render("auth/login.html", {"error": "Invalid credentials"})

        session_id = self.auth_service.create_session(user)

        response = self.redirect("/dashboard")
        response["headers"]["Set-Cookie"] = f"session_id={session_id}; Path=/; HttpOnly"

        logger.info(f"User '{username}' logged in")

        return response

    def logout(self, request):
        cookies = request.get("cookies", {})
        session_id = cookies.get("session_id")

        if session_id:
            self.auth_service.destroy_session(session_id)

        response = self.redirect("/login")
        response["headers"]["Set-Cookie"] = "session_id=deleted; Path=/; Max-Age=0; HttpOnly"

        return response