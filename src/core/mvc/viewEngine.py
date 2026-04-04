def render(template, context):
    path = f"src/views/{template}"

    with open(path, "r", encoding="utf-8") as f:
        html = f.read()

    for key, value in context.items():
        if isinstance(value, list):
            items = ""
            for item in value:
                items += f"<li>{item.username}</li>"
            html = html.replace("{{" + key + "}}", items)
        else:
            html = html.replace("{{" + key + "}}", str(value))

    return html