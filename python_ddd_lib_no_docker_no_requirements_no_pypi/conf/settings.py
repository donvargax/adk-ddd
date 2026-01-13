from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    project_name: str = "python-ddd-lib-no-docker-no-requirements-no-pypi"
    debug: bool = False
