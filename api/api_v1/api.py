from fastapi import APIRouter

from api.api_v1.endpoints import statistics

from .endpoints import (
    cart,
    login,
    product,
    profil_specs_by_branch,
    profil_specs_by_length,
    provider,
    user,
)
from .endpoints.frontend_views import profil_by_branch, profil_by_length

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
    tags=["Profil specs by length"],
)
api_router.include_router(
    profil_specs_by_branch.router,
    prefix="/specs-branch",
    tags=["Profil specs by branch"],
)
# api_router.include_router(order.router, prefix="/orders", tags=["Orders"])
api_router.include_router(
    profil_by_branch.router,
    prefix="/profil-specs-branch",
    tags=["Product by branch view"],
)
api_router.include_router(
    profil_by_length.router,
    prefix="/profil-specs-length",
    tags=["Product by length view"],
)
api_router.include_router(cart.router, prefix="/cart", tags=["Cart"])
api_router.include_router(
    statistics.router, prefix="/statistics", tags=["Statistics"]
)
