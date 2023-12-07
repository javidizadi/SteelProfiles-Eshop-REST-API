from datetime import datetime, timedelta
from typing import Any

from pydantic import RedisDsn
from redis import asyncio as aioredis

from core.config import settings
from schemas.cart import CartInDB, CartItem, CartItemCreate, CartItemUpdate

_CART_DELETE_TIME = timedelta(days=5)


class CartService:
    def __init__(self, redis_url: RedisDsn) -> None:
        self._url = redis_url.__str__()

    def connect(self) -> None:
        self._client = aioredis.from_url(
            url=self._url,
            decode_responses=True,
        )

    async def close(self) -> None:
        await self._client.aclose()

    async def get_cart(self, user_id: Any) -> CartInDB | None:
        result = await self._client.hgetall(cart_hash(user_id))  # type: ignore

        if not result:
            return None

        return CartInDB(
            user_id=user_id,
            updated_at=result["updated_at"],
            items=[
                CartItem(product_id=get_product_id(key), amount=result[key])
                for key in result.keys()
                if key != "updated_at"
            ],
        )

    async def remove_cart(self, user_id: Any) -> bool:
        result = await self._client.delete(cart_hash(user_id))
        return bool(result)

    async def get_cart_item(
        self, user_id: Any, product_id: int
    ) -> CartItem | None:
        result = await self._client.hget(
            cart_hash(user_id), cart_item_hash(product_id)
        )  # type: ignore

        if not result:
            return None

        return CartItem(product_id=product_id, amount=float(result))

    async def add_cart_item(self, user_id: Any, item: CartItemCreate) -> bool:
        hash = cart_hash(user_id)
        result = await self._client.hmset(  # type: ignore
            hash,
            mapping={
                cart_item_hash(item.product_id): item.amount,
                "updated_at": datetime.utcnow().isoformat(),
            },
        )
        await self._client.expire(hash, _CART_DELETE_TIME)
        return bool(result)

    async def rem_cart_item(self, user_id: Any, product_id: int) -> bool:
        result = await self._client.hdel(  # type: ignore
            cart_hash(user_id), cart_item_hash(product_id)  # type: ignore
        )
        if not result:
            return False

        cart = await self.get_cart(user_id=user_id)
        if not cart:
            return False

        if not cart.items:
            return await self.remove_cart(user_id)

        return bool(result)

    async def update_cart_item(
        self, user_id: Any, product_id: int, changed_item: CartItemUpdate
    ) -> bool:
        return await self.add_cart_item(
            user_id,
            item=CartItemCreate(
                product_id=product_id, amount=changed_item.amount
            ),
        )

    async def item_exists(self, user_id, product_id: int) -> bool:
        return await self._client.hget(
            cart_hash(user_id), cart_item_hash(product_id)
        )  # type: ignore


cart_service = CartService(settings.REDIS_CART_URL)


def cart_hash(user_id: Any) -> str:
    return f"cart-{user_id}"


def cart_item_hash(product_id: int) -> str:
    return f"item-{product_id}"


def get_product_id(cart_item_hash: str) -> int:
    return int(cart_item_hash.replace("item-", ""))
