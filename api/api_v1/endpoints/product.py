from typing import Annotated, List

from fastapi import (APIRouter, Body, Depends, HTTPException, Path, Query,
                     status)
from sqlalchemy.ext.asyncio import AsyncSession

import crud
import schemas
from api import deps

router = APIRouter()

PRODUCT_NOT_FOUND = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND, detail="Product not found."
)


@router.get("/", response_model=List[schemas.Product])
async def get_active_products(
    limit: Annotated[int, Query(ge=0)] = 100,
    offset: Annotated[int, Query(ge=0)] = 0,
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Get products
    """
    result = await crud.product.get_multi(
        db=db, active_sub_category=True, limit=limit, skip=offset
    )
    return result


@router.get("/{provider_id}", response_model=List[schemas.Product])
async def get_active_products_by_provider(
    provider_id: Annotated[int, Path(gt=0)],
    limit: Annotated[int, Query(gt=0)],
    skip: Annotated[int, Query(gt=0)],
    db: AsyncSession = Depends(deps.get_db),
):
    return await crud.product.get_multi(
        db=db,
        provider_id=provider_id,
        active_sub_category=True,
        limit=limit,
        skip=skip,
    )


@router.get("/{product_id}", response_model=schemas.Product)
async def get_active_product_by_id(
    product_id: Annotated[int, Path(ge=1)],
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Get a product by ID
    """
    result = await crud.product.get(
        db=db, id=product_id, is_active_fillter=True
    )

    if not result:
        raise PRODUCT_NOT_FOUND

    return result


@router.post(
    "/",
    response_model=schemas.Product,
    dependencies=[Depends(deps.get_current_active_superuser)],
)
async def create_product(
    product_in: schemas.ProductCreate,
    provider_id: Annotated[int | None, Body(gt=0)] = None,
    sub_category_id: Annotated[int | None, Body(gt=0)] = None,
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Create a product
    """
    return await crud.product.create(
        db=db,
        sub_category_id=sub_category_id,
        provider_id=provider_id,
        obj_in=product_in,
    )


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
    product = await crud.product.get(db, id=product_id)
    if not product:
        raise PRODUCT_NOT_FOUND
    return await crud.product.update(db=db, obj_in=product_in, db_obj=product)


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
    product = await crud.product.get(db, id=product_id)
    if not product:
        raise PRODUCT_NOT_FOUND
    return await crud.product.delete(db, id=product_id)
