from jinja2 import Environment, PackageLoader

env = Environment(
    loader=PackageLoader("python_ddd_lib_no_docker_no_requirements_no_pypi"),
    autoescape=True,
)
