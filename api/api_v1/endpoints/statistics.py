from datetime import datetime
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import BaseModel
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from api import deps
from core.config import settings
from crud import crud_product, crud_user
from models.order import Order, Order_Status
from models.order_item import OrderItem
from models.product import Product

router = APIRouter()


class TotalIncomingOut(BaseModel):
    incoming_rial: float


@router.get(
    "/total-incoming",
    dependencies=[Depends(deps.get_current_active_superuser)],
    response_model=TotalIncomingOut,
)
async def get_total_incoming(
    from_date: Annotated[datetime | None, Query()] = None,
    to_date: Annotated[datetime | None, Query()] = None,
    product_id: Annotated[int | None, Query(ge=0)] = None,
    order_status: Annotated[Order_Status | None, Query()] = None,
    user_id: Annotated[int | None, Query(ge=0)] = None,
    db: AsyncSession = Depends(deps.get_db),
):
    if from_date and to_date and from_date > to_date:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="from_date is earlier than to_date",
        )

    if product_id is not None:
        if not await crud_product.product.get(db, id=product_id):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found.",
            )
    if user_id is not None:
        if not await crud_user.user.get(db, id=user_id):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found.",
            )

    q = select(func.sum(OrderItem.price_rial))

    if product_id is not None:
        q = q.filter(OrderItem.product_id.__eq__(product_id))

    if from_date:
        q = q.filter(OrderItem.created_at.__ge__(from_date))

    if to_date:
        q = q.filter(OrderItem.created_at.__le__(to_date))

    if order_status or user_id is not None:
        q = q.join(Order)

    if order_status:
        q = q.filter(Order.order_status.__eq__(order_status.name))

    if user_id is not None:
        q = q.filter(Order.user_id.__eq__(user_id))

    result = await db.scalar(q)

    if not result:
        result = 0

    return TotalIncomingOut(incoming_rial=result)


class SoldItemCountOut(BaseModel):
    branch_count: int


@router.get(
    "/sold-item",
    dependencies=[Depends(deps.get_current_active_superuser)],
    response_model=SoldItemCountOut,
)
async def get_count_of_sold_items(
    from_date: Annotated[datetime | None, Query()] = None,
    to_date: Annotated[datetime | None, Query()] = None,
    product_id: Annotated[int | None, Query(ge=0)] = None,
    order_status: Annotated[Order_Status | None, Query()] = None,
    user_id: Annotated[int | None, Query(ge=0)] = None,
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Get count of sold profils by branch
    """
    if from_date and to_date and from_date > to_date:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="from_date is earlier than to_date",
        )

    if product_id is not None:
        if not await crud_product.product.get(db, id=product_id):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found.",
            )
    if user_id is not None:
        if not await crud_user.user.get(db, id=user_id):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found.",
            )

    q = (
        select(func.sum(OrderItem.amount))
        .join(Product)
        .filter(
            Product.category_id == settings.CATEGORIES.PROFIL_BY_BRANCH.value
        )
    )

    if product_id is not None:
        q = q.filter(OrderItem.product_id.__eq__(product_id))

    if from_date:
        q = q.filter(OrderItem.created_at.__ge__(from_date))

    if to_date:
        q = q.filter(OrderItem.created_at.__le__(to_date))

    if order_status or user_id is not None:
        q = q.join(Order)

    if order_status:
        q = q.filter(Order.order_status.__eq__(order_status.name))

    if user_id is not None:
        q = q.filter(Order.user_id.__eq__(user_id))

    result = await db.scalar(q)

    if not result:
        result = 0

    return SoldItemCountOut(branch_count=result)
