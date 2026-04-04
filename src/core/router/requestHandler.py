from urllib.parse import parse_qs

from src.core.auth.cookieParser import CookieParser
from src.core.logger.logger import logger


class RequestHandler:
    def __init__(self, router):
        self.router = router

    def handle(self, method: str, path: str, headers: dict, body: bytes):
        try:
            request = {
                "method": method,
                "path": path,
                "headers": headers,
                "body": body,
                "data": self._parse_body(headers, body),
                "cookies": self._parse_cookies(headers)
            }

            logger.info(f"{method} {path}")

            response = self.router.dispatch(request)

            if "headers" not in response:
                response["headers"] = {}

            return response

        except Exception as error:
            logger.error(f"Request handling error: {str(error)}")

            return {
                "status": 500,
                "headers": {
                    "Content-Type": "text/html"
                },
                "body": "<h1>500 Internal Server Error</h1>"
            }

    @staticmethod
    def _parse_body(headers: dict, body: bytes):
        if not body:
            return {}

        content_type = headers.get("Content-Type", "")
        raw_data = body.decode("utf-8")

        if "application/x-www-form-urlencoded" in content_type:
            parsed = parse_qs(raw_data)
            return {key: value[0] for key, value in parsed.items()}

        return {}

    @staticmethod
    def _parse_cookies(headers: dict):
        cookie_header = headers.get("Cookie", "")
        return CookieParser.parse(cookie_header)