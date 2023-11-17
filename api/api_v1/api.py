from fastapi import APIRouter

from .endpoints import login, provider, user

api_router = APIRouter()
api_router.include_router(login.router, tags=["login"])
api_router.include_router(user.router, prefix="/users", tags=["users"])
api_router.include_router(
    provider.router, prefix="/providers", tags=["providers"]
)
