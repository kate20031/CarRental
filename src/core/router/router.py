from src.controllers.authController import login_page, login
from src.controllers.userController import list_users, create_user, create_user_page
from src.middlewares.authMiddleware import is_authenticated
from src.core.logger.logger import log
import os

def handle_request(req, method):
    path = req.path.split("?")[0]

    log(f"{method} {path}")

    # STATIC
    if path.startswith("/static/"):
        file_path = "src" + path

        if os.path.exists(file_path):
            req.send_response(200)

            if file_path.endswith(".css"):
                req.send_header("Content-Type", "text/css")

            req.end_headers()

            with open(file_path, "rb") as f:
                req.wfile.write(f.read())
        else:
            req.send_response(404)
            req.end_headers()

        return

    # ROOT
    if method == "GET" and path == "/":
        req.send_response(302)
        req.send_header("Location", "/login")
        req.end_headers()
        return

    # AUTH
    if method == "GET" and path == "/login":
        return login_page(req)

    if method == "POST" and path == "/login":
        return login(req)

    # AUTH GUARD
    if (path.startswith("/users") or path == "/create") and not is_authenticated(req):
        req.send_response(302)
        req.send_header("Location", "/login")
        req.end_headers()
        return

    # USERS
    if method == "GET" and path == "/users":
        return list_users(req)

    # create page
    if method == "GET" and path == "/users/create":
        return create_user_page(req)

    # create action
    if method == "POST" and path == "/users/create":
        return create_user(req)
    # 404
    req.send_response(404)
    req.end_headers()
    req.wfile.write(b"404 Not Found")