from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    api_key: Optional[str] = None

    api_base_url: str = "https://openrouter.ai/api/v1"
    model_name: str = "qwen/qwen-2.5-vl-7b-instruct:free"

    app_host: str = "0.0.0.0"
    app_port: int = 8000
    frontend_url: str = "http://localhost:5500"

    database_url: str = "sqlite:///./requests.db"

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
