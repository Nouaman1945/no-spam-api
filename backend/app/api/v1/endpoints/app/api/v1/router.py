from fastapi import APIRouter

from app.api.v1.endpoints import root

router = APIRouter()

router.include_router(root.router)