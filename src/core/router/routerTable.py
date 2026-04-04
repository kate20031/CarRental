class RouterTable:
    def __init__(self):
        self.routes = {}

    def add(self, method: str, path: str, handler, middlewares=None):
        method = method.upper()

        if middlewares is None:
            middlewares = []

        key = (method, path)
        self.routes[key] = {
            "handler": handler,
            "middlewares": middlewares
        }

    def get(self, method: str, path: str):
        method = method.upper()
        return self.routes.get((method, path))