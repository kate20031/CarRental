from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape


class ViewEngine:
    def __init__(self):
        base_dir = Path(__file__).resolve().parents[2]
        templates_path = base_dir / "views"

        self.env = Environment(
            loader=FileSystemLoader(str(templates_path)),
            autoescape=select_autoescape(["html", "xml"])
        )

    def render(self, template_name: str, context: dict | None = None):
        context = context or {}

        if "user" not in context:
            context["user"] = None

        template = self.env.get_template(template_name)
        return template.render(**context)