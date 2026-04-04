class ResponseHelper:

    @staticmethod
    def html(body: str, status: int = 200):
        return {
            "status": status,
            "headers": {
                "Content-Type": "text/html; charset=utf-8"
            },
            "body": body
        }

    @staticmethod
    def json(data: dict, status: int = 200):
        import json

        return {
            "status": status,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps(data)
        }

    @staticmethod
    def redirect(location: str):
        return {
            "status": 302,
            "headers": {
                "Location": location
            },
            "body": ""
        }

    @staticmethod
    def error(message: str = "Error", status: int = 500):
        return {
            "status": status,
            "headers": {
                "Content-Type": "text/html; charset=utf-8"
            },
            "body": f"<h1>{status}</h1><p>{message}</p>"
        }