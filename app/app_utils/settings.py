from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    project_name: str = "adk-agent-from-ddd"
    debug: bool = False


settings = Settings()
