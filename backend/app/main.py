from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.logging import setup_logging
from app.api.v1.router import router
from app.core.config import settings
from app.middleware.request_logger import RequestLoggerMiddleware


setup_logging()

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description=settings.APP_DESCRIPTION,
    contact={
        "name": "No-Spam API",
        "url": "https://github.com/Nouaman1945/no-spam-api",
    },
    license_info={
        "name": "MIT",
    },
)


app.add_middleware(RequestLoggerMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(
    router,
    prefix=settings.API_PREFIX,
)