import time
import logging

from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger()


class RequestLoggerMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request, call_next):

        start = time.time()

        response = await call_next(request)

        elapsed = round((time.time() - start) * 1000, 2)

        logger.info(
            f"{request.method} {request.url.path} -> {response.status_code} ({elapsed} ms)"
        )

        return response