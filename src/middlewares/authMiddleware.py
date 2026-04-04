def is_authenticated(req):
    cookie = req.headers.get("Cookie")
    return cookie and "sid=" in cookie