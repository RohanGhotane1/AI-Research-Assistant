import time

from fastapi import Request

from starlette.middleware.base import BaseHTTPMiddleware

from app.core.logger import logger


class LoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):

        start = time.perf_counter()

        logger.info(
            f"Incoming {request.method} {request.url.path}"
        )

        response = await call_next(request)

        elapsed = (time.perf_counter() - start) * 1000

        logger.info(
            f"Completed {request.method} "
            f"{request.url.path} "
            f"({response.status_code}) "
            f"{elapsed:.2f} ms"
        )

        return response
