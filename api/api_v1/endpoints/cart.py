from typing import Annotated, List

from fastapi import APIRouter, Depends, HTTPException, Path, status
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from api import deps
from api.api_v1.endpoints.frontend_views.profil_by_branch import (
    ProfilByBranchOut,
)
from api.api_v1.endpoints.frontend_views.profil_by_length import (
    ProfilByLengthOut,
)
from api.deps import get_current_active_user, get_db
from core.config import settings
from crud import (
    crud_product,
    crud_profil_by_branch_view,
    crud_profil_by_length_view,
)
from models.user import User
from schemas.cart import CartItem, CartItemCreate, CartItemUpdate
from utils.cart import cart_service

router = APIRouter()


class ProfilByLengthCartItem(BaseModel):
    item: ProfilByLengthOut
    amount: float


class ProfilByBranchCartItem(BaseModel):
    item: ProfilByBranchOut
    amount: float


class CartView(BaseModel):
    profil_by_length: List[ProfilByLengthCartItem] = []
    profil_by_branch: List[ProfilByBranchCartItem] = []


@router.get("/", response_model=CartView)
async def get_cart(
    user: User = Depends(deps.get_current_active_user),
    db: AsyncSession = Depends(deps.get_db),
) -> CartView:
    cart = await cart_service.get_cart(user.id)
    if not cart:
        return CartView()

    product_id_list = [cart_item.product_id for cart_item in cart.items]

    by_length = [
        ProfilByLengthOut(**product.__dict__)
        for product in await crud_profil_by_length_view.profil_by_length.get_multi_by_id(  # noqa:E501
            db=db, product_id_list=product_id_list
        )
    ]
    by_branch = [
        ProfilByBranchOut(**product.__dict__)
        for product in await crud_profil_by_branch_view.profil_by_branch.get_multi_by_id(  # noqa:E501
            db=db, product_id_list=product_id_list
        )
    ]

    lst = [
        ProfilByBranchCartItem(
            item=product,
            amount=next(
                cart_item.amount
                for cart_item in cart.items
                if cart_item.product_id == product.product_id
            ),
        )
        for product in by_branch
    ]

    lst2 = [
        ProfilByLengthCartItem(
            item=product,
            amount=next(
                cart_item.amount
                for cart_item in cart.items
                if cart_item.product_id == product.product_id
            ),
        )
        for product in by_length
    ]
    return CartView(
        profil_by_length=lst2,
        profil_by_branch=lst,
    )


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

    if (
        product.category_id == settings.CATEGORIES.PROFIL_BY_BRANCH.value
        and not item.amount.is_integer()
    ):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Amount of profil by branch must be integer.",
        )

    result = await cart_service.add_cart_item(
        user_id=user.id,
        category_id=product.category_id,
        item=item,
    )
    if not result:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to save cart item.",
        )

    return result


@router.patch("/{product_id}", response_model=CartItem)
async def update_cart_item(
    product_id: Annotated[int, Path(ge=0)],
    changed_item: CartItemUpdate,
    user: User = Depends(get_current_active_user),
):
    current_item = await cart_service.get_cart_item(
        user_id=user.id, product_id=product_id
    )
    if not current_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cart item not found.",
        )

    if (
        current_item.category_id == settings.CATEGORIES.PROFIL_BY_BRANCH.value
        and not changed_item.amount.is_integer()
    ):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Amount of profil by branch must be integer.",
        )

    if not await cart_service.update_cart_item(
        user_id=user.id, product_id=product_id, changed_item=changed_item
    ):
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update cart item.",
        )

    return CartItem(
        product_id=product_id,
        amount=changed_item.amount,
        category_id=current_item.category_id,
    )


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
