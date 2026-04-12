from urllib.parse import urlparse, parse_qs

from src.core.logger.logger import logger


class Router:
    def __init__(self, router_table):
        self.router_table = router_table

    def dispatch(self, request: dict):
        method = request.get("method", "GET").upper()
        raw_path = request.get("path", "/")

        parsed_url = urlparse(raw_path)
        clean_path = parsed_url.path
        raw_query = parse_qs(parsed_url.query)

        query = {}
        for key, value in raw_query.items():
            query[key] = value[0] if len(value) == 1 else value

        request["path"] = clean_path
        request["query"] = query


        session = request.get("session")
        if session:
            role = session.get("role", "unknown")
            username = session.get("username", "unknown")
            logger.info(f"{role}:{username} {method} {clean_path}")
        else:
            logger.info(f"guest {method} {clean_path}")

        route = self.router_table.get(method, clean_path)

        if not route:
            logger.warning(f"Route not found: {method} {clean_path}")
            return self.not_found()

        middlewares = route.get("middlewares", [])
        for middleware in middlewares:
            middleware_response = middleware.handle(request)
            if middleware_response is not None:
                return middleware_response

        handler = route["handler"]
        return handler(request)

    @staticmethod
    def not_found():
        return {
            "status": 404,
            "headers": {
                "Content-Type": "text/html"
            },
            "body": "<h1>404 Not Found</h1>"
        }