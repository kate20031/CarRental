from src.core.mvc.viewEngine import ViewEngine


class ControllerBase:

    def __init__(self):
        self.view_engine = ViewEngine()

    def render(self, template_name: str, context: dict = None):
        if context is None:
            context = {}

        html = self.view_engine.render(template_name, context)

        return {
            "status": 200,
            "headers": {
                "Content-Type": "text/html"
            },
            "body": html
        }

    def redirect(self, location: str):
        return {
            "status": 302,
            "headers": {
                "Location": location
            },
            "body": ""
        }