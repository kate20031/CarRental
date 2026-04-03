from src.core.auth.sessionManager import create_session
from urllib.parse import parse_qs

def login_page(req):
    html = open("src/views/auth/login.html").read()
    req.send_response(200)
    req.end_headers()
    req.wfile.write(html.encode())

from src.core.auth.sessionManager import create_session
from urllib.parse import parse_qs


def login_page(req):
    with open("src/views/auth/login.html", "r", encoding="utf-8") as f:
        html = f.read()

    req.send_response(200)
    req.send_header("Content-Type", "text/html; charset=utf-8")
    req.end_headers()
    req.wfile.write(html.encode())


def login(req):
    length = int(req.headers.get("Content-Length", 0))
    body = req.rfile.read(length).decode()

    data = parse_qs(body)

    username = data.get("username", [""])[0]
    password = data.get("password", [""])[0]

    if username == "admin" and password == "1234":
        sid = create_session(username)

        req.send_response(302)
        req.send_header("Set-Cookie", f"sid={sid}; Path=/")
        req.send_header("Location", "/users")
        req.end_headers()
    else:
        req.send_response(401)
        req.send_header("Content-Type", "text/plain; charset=utf-8")
        req.end_headers()
        req.wfile.write(b"Invalid credentials")