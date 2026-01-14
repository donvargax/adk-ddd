from jinja2 import Environment, PackageLoader

env = Environment(
    loader=PackageLoader("app"),
    autoescape=True,
)
