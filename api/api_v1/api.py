from fastapi import APIRouter

from .endpoints import login, product, provider, user

api_router = APIRouter()
api_router.include_router(login.router, tags=["Login"])
api_router.include_router(user.router, prefix="/users", tags=["Users"])
api_router.include_router(
    provider.router, prefix="/providers", tags=["Providers"]
)
api_router.include_router(
    product.router, prefix="/products", tags=["Products"]
)
