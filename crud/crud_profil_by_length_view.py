from typing import List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.product import Product
from models.views.profil_view import ProfilByLengthView


class CRUDProfilByLengthView:
    async def get(
        self,
        db: AsyncSession,
        product_id: int,
    ) -> ProfilByLengthView | None:
        q = select(ProfilByLengthView).filter(
            ProfilByLengthView.product_id.__eq__(product_id)
        )
        return await db.scalar(q)

    async def get_multi(
        self,
        db: AsyncSession,
        skip: int = 0,
        limit: int = 100,
        active_filter: bool = True,
    ) -> List[ProfilByLengthView]:
        q = select(ProfilByLengthView).limit(limit).offset(skip)

        if active_filter:
            q = q.join(
                Product, ProfilByLengthView.product_id == Product.id
            ).filter(Product.is_active.__eq__(True))

        return list((await db.scalars(q)).all())

    async def get_multi_by_id(
        self, db: AsyncSession, *, product_id_list: List[int]
    ) -> List[ProfilByLengthView]:
        q = select(ProfilByLengthView).where(
            ProfilByLengthView.product_id.in_(product_id_list)
        )
        return list((await db.scalars(q)).all())


profil_by_length = CRUDProfilByLengthView()
