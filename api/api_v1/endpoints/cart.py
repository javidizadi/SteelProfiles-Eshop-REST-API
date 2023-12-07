from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, status
from sqlalchemy.ext.asyncio import AsyncSession

from api.deps import get_current_active_user, get_db
from crud import crud_product
from models.user import User
from schemas.cart import Cart, CartItem, CartItemCreate, CartItemUpdate
from utils.cart import cart_service

router = APIRouter()


@router.get("/", response_model=Cart)
async def get_cart(
    user: User = Depends(get_current_active_user),
) -> Cart:
    result = await cart_service.get_cart(user.id)
    if not result:
        return Cart(items=[])
    return result


@router.post("/", response_model=CartItem, status_code=status.HTTP_201_CREATED)
async def create_cart_item(
    item: CartItemCreate,
    user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db),
):
    product = await crud_product.product.get(db, id=item.product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Product not found."
        )

    if not await cart_service.add_cart_item(user_id=user.id, item=item):
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to save cart item.",
        )

    return item


@router.patch("/{product_id}", response_model=CartItem)
async def update_cart_item(
    product_id: Annotated[int, Path(ge=0)],
    changed_item: CartItemUpdate,
    user: User = Depends(get_current_active_user),
):
    if not await cart_service.item_exists(
        user_id=user.id, product_id=product_id
    ):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cart item not found.",
        )

    if not await cart_service.update_cart_item(
        user_id=user.id, product_id=product_id, changed_item=changed_item
    ):
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update cart item.",
        )

    return CartItem(product_id=product_id, amount=changed_item.amount)


@router.delete("/{product_id}", response_model=CartItem)
async def delete_cart_item(
    product_id: Annotated[int, Path(ge=0)],
    user: User = Depends(get_current_active_user),
):
    item = await cart_service.get_cart_item(
        user_id=user.id, product_id=product_id
    )
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cart item not found.",
        )

    if not await cart_service.rem_cart_item(
        user_id=user.id, product_id=product_id
    ):
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete cart item.",
        )

    return item
