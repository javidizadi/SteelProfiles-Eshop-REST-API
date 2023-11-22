from typing import Annotated, List

from fastapi import APIRouter, Depends, HTTPException, Path, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

import crud
import schemas
from api import deps
from models.user import User
from schemas.order import OrderCreate, OrderUpdate

router = APIRouter()

_NOT_FOUND = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND, detail="Order not found."
)


@router.get("/", response_model=List[schemas.Order])
async def get_orders(
    limit: Annotated[int, Query(gt=0)] = 100,
    offset: Annotated[int, Query(gt=0)] = 0,
    user: User = Depends(deps.get_current_active_user),
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Get list of user's orders
    """
    return await crud.order.get_multi(
        db=db, user_id=user.id, limit=limit, skip=offset
    )


@router.get("/{id}", response_model=schemas.Order)
async def get_order_by_id(
    id: Annotated[int, Path(gt=0)],
    user: User = Depends(deps.get_current_active_user),
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Get order by ID
    """
    result = await crud.order.get(db=db, user_id=user.id, id=id)
    if not result:
        raise _NOT_FOUND
    return result


@router.post("/", response_model=schemas.Order)
async def create_order(
    order_in: OrderCreate,
    user: User = Depends(deps.get_current_active_user),
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Create order
    """
    return await crud.order.create(db=db, user_id=user.id, obj_in=order_in)


@router.patch("/{id}", response_model=schemas.Order)
async def patch_order(
    order_in: OrderUpdate,
    id: Annotated[int, Path(gt=0)],
    user: User = Depends(deps.get_current_active_user),
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Patch order by ID
    """
    order = await crud.order.get(db=db, user_id=user.id, id=id)
    if not order:
        raise _NOT_FOUND

    return await crud.order.update(db=db, db_obj=order, obj_in=order_in)


@router.delete(
    "/{id}",
    response_model=schemas.Order,
    dependencies=[Depends(deps.get_current_active_superuser)],
)
async def delete_order(
    id: Annotated[int, Path(gt=0)], db: AsyncSession = Depends(deps.get_db)
):
    """
    Delete order by ID
    """
    return await crud.order.delete(db=db, id=id)
