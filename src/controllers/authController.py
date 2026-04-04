from urllib.parse import parse_qs
from src.core.auth.sessionManager import create_session

def login_page(req):
    with open("src/views/auth/login.html", "r") as f:
        html = f.read()

    req.send_response(200)
    req.send_header("Content-Type", "text/html; charset=utf-8")
    req.end_headers()

    req.wfile.write(html.encode("utf-8"))

def login(req):
    from urllib.parse import parse_qs
    from src.core.auth.sessionManager import create_session
    from src.dao.userDAO import get_user_by_credentials

    length = int(req.headers.get("Content-Length"))
    body = req.rfile.read(length).decode()
    data = parse_qs(body)

    username = data.get("username", [""])[0]
    password = data.get("password", [""])[0]

    # 🔥 ОЦЕ ЗАМІНА conn.cursor()
    user = get_user_by_credentials(username, password)

    if user:
        sid = create_session(user.username)

        req.send_response(302)
        req.send_header("Set-Cookie", f"sid={sid}")
        req.send_header("Location", "/users")
        req.end_headers()
    else:
        req.send_response(401)
        req.end_headers()
        req.wfile.write(b"Invalid credentials")