from typing import Optional

from sqlalchemy import update
from sqlalchemy.ext.asyncio import AsyncSession

from crud.base import CRUDBase
from models.product import Product
from models.provider import Provider
from schemas.provider import ProviderCreate, ProviderUpdate


class CRUDProvider(CRUDBase[Provider, ProviderCreate, ProviderUpdate]):
    async def delete(self, db: AsyncSession, *, id: int) -> Optional[Provider]:
        q = (
            update(Product)
            .values(provider_id=None)
            .where(Product.provider_id == id)
        )
        await db.execute(q)
        return await super().delete(db=db, id=id)


provider = CRUDProvider(Provider)
