from typing import Annotated, List

from fastapi import APIRouter, Body, Depends, Path, Query
from sqlalchemy.ext.asyncio import AsyncSession

import schemas
from api import deps

router = APIRouter()


@router.get("/", response_model=List[schemas.Product])
async def get_products(
    limit: Annotated[int, Query(ge=0)] = 100,
    offset: Annotated[int, Query(ge=0)] = 0,
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Get products
    """
    pass


@router.get("/{product_id}", response_model=schemas.Product)
async def get_product_by_id(
    product_id: Annotated[int, Path(ge=1)],
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Get a product by ID
    """
    pass


@router.post(
    "/",
    response_model=schemas.Product,
    dependencies=[Depends(deps.get_current_active_superuser)],
)
async def create_product(
    product_in: schemas.ProductCreate,
    provider_id: Annotated[int | None, Body(gt=0)],
    sub_category_id: Annotated[int | None, Body(gt=0)],
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Create a product
    """
    pass


@router.patch(
    "/{product_id}",
    dependencies=[Depends(deps.get_current_active_superuser)],
    response_model=schemas.Product,
)
async def patch_product(
    product_id: Annotated[int, Path(ge=1)],
    product_in: schemas.ProductUpdate,
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Patch a product by ID
    """
    pass


@router.delete(
    "/{product_id}",
    dependencies=[Depends(deps.get_current_active_superuser)],
    response_model=schemas.Product,
)
async def delete_product(
    product_id: Annotated[int, Path(ge=1)],
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Delete a product by ID
    """
    pass
