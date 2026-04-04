import os
from jinja2 import Environment, FileSystemLoader, select_autoescape


class ViewEngine:

    def __init__(self):
        templates_path = os.path.join(os.getcwd(), "src", "views")

        self.env = Environment(
            loader=FileSystemLoader(templates_path),
            autoescape=select_autoescape(['html', 'xml'])
        )

    def render(self, template_name: str, context: dict):
        template = self.env.get_template(template_name)

        # додаємо глобальні змінні (наприклад user)
        if "user" not in context:
            context["user"] = None

        return template.render(**context)