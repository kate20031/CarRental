class AuthController:
    def __init__(self, auth_service, session_manager, view_engine, logger=None):
        self.auth_service = auth_service
        self.session_manager = session_manager
        self.view_engine = view_engine
        self.logger = logger

    def login_page(self, request: dict):
        user = self.session_manager.get_user_from_request(request.get("headers", {}))

        if user:
            redirect_to = "/admin/dashboard" if user["role"] == "admin" else "/client/dashboard"
            return {
                "status": 302,
                "headers": {"Location": redirect_to},
                "body": ""
            }

        html = self.view_engine.render("auth/login.html", {
            "title": "Login",
            "user": None,
            "error": None
        })

        return {
            "status": 200,
            "headers": {"Content-Type": "text/html; charset=utf-8"},
            "body": html
        }

    def login(self, request: dict):
        data = request.get("data", {})
        username = (data.get("username") or "").strip()
        password = (data.get("password") or "").strip()

        user = self.auth_service.login(username, password)

        if not user:
            html = self.view_engine.render("auth/login.html", {
                "title": "Login",
                "user": None,
                "error": "Invalid username or password"
            })
            return {
                "status": 401,
                "headers": {"Content-Type": "text/html; charset=utf-8"},
                "body": html
            }

        session_id = self.session_manager.create_session(user)
        redirect_to = "/admin/dashboard" if user["role"] == "admin" else "/client/dashboard"

        if self.logger:
            self.logger.info(f"User '{user['username']}' with role '{user['role']}' logged in")

        return {
            "status": 302,
            "headers": {
                "Location": redirect_to,
                "Set-Cookie": f"session_id={session_id}; Path=/; HttpOnly; SameSite=Lax"
            },
            "body": ""
        }

    def logout(self, request: dict):
        self.session_manager.destroy_session(request.get("headers", {}))

        return {
            "status": 302,
            "headers": {
                "Location": "/login",
                "Set-Cookie": "session_id=; Path=/; HttpOnly; SameSite=Lax; Max-Age=0"
            },
            "body": ""
        }

    def register_page(self, request: dict):
        html = self.view_engine.render("auth/register.html", {
            "title": "Register",
            "user": None,
            "error": None
        })

        return {
            "status": 200,
            "headers": {"Content-Type": "text/html; charset=utf-8"},
            "body": html
        }

    def register(self, request: dict):
        data = request.get("data", {})

        username = (data.get("username") or "").strip()
        password = (data.get("password") or "").strip()
        passport = (data.get("passport_data") or "").strip()
        full_name = data.get("full_name")

        if not username or not password or not passport:
            html = self.view_engine.render("auth/register.html", {
                "error": "Заповніть всі поля",
                "user": None
            })
            return {
                "status": 400,
                "headers": {"Content-Type": "text/html"},
                "body": html
            }

        try:
            self.auth_service.register(username, password, passport, full_name)

            return {
                "status": 302,
                "headers": {"Location": "/login"},
                "body": ""
            }

        except Exception:
            html = self.view_engine.render("auth/register.html", {
                "error": "Такий користувач вже існує",
                "user": None
            })
            return {
                "status": 400,
                "headers": {"Content-Type": "text/html"},
                "body": html
            }
