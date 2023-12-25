from datetime import datetime, timedelta
from json import dumps as json_dumps
from json import loads as json_load_str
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
                get_cart_item_obj(result[key])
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

        item = get_cart_item_obj(json_str=result)
        return CartItem(
            product_id=product_id,
            amount=item.amount,
            category_id=item.category_id,
        )

    async def add_cart_item(
        self,
        user_id: Any,
        category_id: int,
        item: CartItemCreate,
    ) -> CartItem | None:
        hash = cart_hash(user_id)
        await self._client.hmset(  # type: ignore
            hash,
            mapping={
                cart_item_hash(item.product_id): get_cart_item_json(
                    CartItem(
                        **item.model_dump(exclude_unset=True),
                        category_id=category_id,
                    )
                ),
                "updated_at": datetime.utcnow().isoformat(),
            },
        )
        await self._client.expire(hash, _CART_DELETE_TIME)
        return await self.get_cart_item(user_id, product_id=item.product_id)

    async def rem_cart_item(self, user_id: Any, product_id: int) -> bool:
        return await self._client.hdel(  # type: ignore
            cart_hash(user_id), cart_item_hash(product_id)  # type: ignore
        )

    async def update_cart_item(
        self,
        user_id: Any,
        product_id: int,
        changed_item: CartItemUpdate,
    ) -> CartItem | None:
        current_item = await self.get_cart_item(
            user_id=user_id, product_id=product_id
        )
        if not current_item:
            return None

        return await self.add_cart_item(
            user_id,
            category_id=current_item.category_id,
            item=CartItemCreate(
                product_id=product_id,
                amount=changed_item.amount,
            ),
        )

    async def item_exists(self, user_id, product_id: int) -> bool:
        return await self._client.hexists(
            cart_hash(user_id), cart_item_hash(product_id)
        )  # type: ignore

    async def remove_item_from_all_carts(self, product_id: int) -> bool:
        success = True
        item_hash = cart_item_hash(product_id)
        for hash in await self._client.keys():
            if await self._client.hexists(
                hash, item_hash  # type: ignore
            ) and not await self._client.hdel(
                hash, item_hash  # type: ignore
            ):  # type: ignore
                success = False
        return success


cart_service = CartService(settings.REDIS_CART_URL)


def cart_hash(user_id: Any) -> str:
    return f"cart-{user_id}"


def cart_item_hash(product_id: int) -> str:
    return f"item-{product_id}"


def get_product_id(cart_item_hash: str) -> int:
    return int(cart_item_hash.replace("item-", ""))


def get_cart_item_json(item: CartItem) -> str:
    obj = item.model_dump(exclude_unset=True)
    return json_dumps(obj)


def get_cart_item_obj(json_str: str) -> CartItem:
    print(json_str)
    obj_dict = dict(json_load_str(json_str))
    return CartItem(**obj_dict)
