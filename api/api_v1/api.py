from fastapi import APIRouter

from .endpoints import (login, order, product,
                        profil_specs_by_branch, profil_specs_by_length,
                        provider, user)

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
    profil_specs_by_length.router,
    prefix="/specs-length",
    tags=["Profil specifications by lengh"],
)
api_router.include_router(
    profil_specs_by_branch.router,
    prefix="/specs-branch",
    tags=["Profil specifications by branch"],
)
api_router.include_router(order.router, prefix="/orders", tags=["Orders"])
