from http.cookies import SimpleCookie


class CookieParser:
    @staticmethod
    def parse(cookie_header: str | None) -> dict:
        if not cookie_header:
            return {}

        cookie = SimpleCookie()
        cookie.load(cookie_header)

        parsed = {}
        for key in cookie.keys():
            parsed[key] = cookie[key].value

        return parsed