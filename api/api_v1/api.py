from fastapi import APIRouter

from .endpoints import login, order, product, profil_specs, provider, user

api_router = APIRouter()
api_router.include_router(login.router, tags=["Login"])
api_router.include_router(user.router, prefix="/users", tags=["Users"])
api_router.include_router(
    provider.router, prefix="/providers", tags=["Providers"]
)
api_router.include_router(
    product.router, prefix="/products", tags=["Products"]
)
api_router.include_router(
    profil_specs.router, prefix="/specs", tags=["Profil Specifications"]
)
api_router.include_router(order.router, prefix="/orders", tags=["Orders"])
