from urllib.parse import parse_qs

from src.core.mvc.viewEngine import render
from src.dao.userDAO import get_all_users, create_user_db


def create_user(req):
    length = int(req.headers.get("Content-Length"))
    body = req.rfile.read(length).decode()
    data = parse_qs(body)

    username = data.get("username", [""])[0]
    password = data.get("password", [""])[0]

    create_user_db(username, password)

    req.send_response(302)
    req.send_header("Location", "/users")
    req.end_headers()

def list_users(req):
    users = get_all_users()

    html = render("users.html", {"users": users})

    req.send_response(200)
    req.send_header("Content-Type", "text/html; charset=utf-8")
    req.end_headers()
    req.wfile.write(html.encode("utf-8"))

def create_user_page(req):
    html = """
    <h1>Create user</h1>
    <form method="POST" action="/users/create">
        <input name="username" placeholder="username">
        <input name="password" type="password" placeholder="password">
        <button>Create</button>
    </form>
    """

    req.send_response(200)
    req.send_header("Content-Type", "text/html; charset=utf-8")
    req.end_headers()
    req.wfile.write(html.encode("utf-8"))