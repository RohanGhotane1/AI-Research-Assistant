from fastapi import FastAPI

from app.api.router import api_router
from app.core.config import settings
from app.core.middleware import LoggingMiddleware
from app.exceptions.handlers import register_exception_handlers

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
)

app.add_middleware(LoggingMiddleware)

register_exception_handlers(app)

app.include_router(api_router)
