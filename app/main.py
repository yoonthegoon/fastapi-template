from fastapi import FastAPI

from app.config import settings
from app.db import init_db
from app.users.controller import router as user_router

app = FastAPI(
    debug=settings.debug,
    title=settings.title,
    on_startup=[init_db],
    root_path="/api/v1",
)
app.include_router(user_router)
