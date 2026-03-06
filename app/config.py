from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    db_url: str
    host: str = "127.0.0.1:8000"
    debug: bool = False
    title: str = "FastAPI Template"


settings = Settings()  # ty: ignore[missing-argument]
