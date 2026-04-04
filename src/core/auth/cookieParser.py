class CookieParser:

    @staticmethod
    def parse(cookie_header: str):
        cookies = {}

        if not cookie_header:
            return cookies

        parts = cookie_header.split(";")

        for part in parts:
            if "=" in part:
                key, value = part.strip().split("=", 1)
                cookies[key] = value

        return cookies