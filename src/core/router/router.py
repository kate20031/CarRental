from src.controllers.authController import login_page, login
from src.controllers.userController import list_users, create_user

def handle_request(req, method):
    path = req.path.split("?")[0]

    if method == "GET" and path == "/":
        req.send_response(302)
        req.send_header("Location", "/login")
        req.end_headers()
        return

    if method == "GET" and path == "/login":
        return login_page(req)

    if method == "POST" and path == "/login":
        return login(req)

    if method == "GET" and path == "/users":
        return list_users(req)

    if method == "POST" and path == "/users/create":
        return create_user(req)

    req.send_response(404)
    req.end_headers()
    req.wfile.write(b"404 Not Found")