from fastapi import APIRouter

from app.api.routes import (
    health,
    admin,
    query
)


api_router = APIRouter()

api_router.include_router(
    health.router,
    tags=["Health"]
)

api_router.include_router(
    admin.router
)

api_router.include_router(
    query.router
)