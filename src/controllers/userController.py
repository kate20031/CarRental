from src.dao.userDAO import get_all_users, create_user_db

def list_users(req):
    users = get_all_users()

    html = open("src/views/users.html").read()
    html = html.replace("{{users}}", str(users))

    req.send_response(200)
    req.end_headers()
    req.wfile.write(html.encode())


def create_user(req):
    length = int(req.headers.get("Content-Length"))
    body = req.rfile.read(length).decode()

    name = body.split("=")[1]

    create_user_db(name)

    req.send_response(302)
    req.send_header("Location", "/users")
    req.end_headers()