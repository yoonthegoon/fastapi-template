from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    db_url: str
    host: str = "127.0.0.1:8000"
    debug: bool = False
    title: str = "FastAPI Template"
    jwt_algorithm: str = "HS256"
    jwt_secret: str
    jwt_exp_minutes: int = 720  # 12 hours


settings = Settings()  # ty: ignore[missing-argument]
