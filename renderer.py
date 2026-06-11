from jinja2 import Environment, FileSystemLoader

def render_digest(weather: dict, news: list[dict], topic: str) -> str:
    env = Environment(loader=FileSystemLoader("templates"))
    template = env.get_template("digest.html")

    html = template.render(
        weather=weather,
        news=news,
        topic=topic
    )

    return html