from sqlalchemy.ext.asyncio import AsyncSession

from models.profil_specification import ProfilSpec
from schemas.profil_specification import (
    ProfileSpecificationCreate,
    ProfileSpecificationUpdate,
)

from .base import CRUDBase


class CRUDProfilSpcefication(
    CRUDBase[
        ProfilSpec, ProfileSpecificationCreate, ProfileSpecificationUpdate
    ]
):
    async def create_for_product(
        self,
        db: AsyncSession,
        *,
        product_id: int,
        obj_in: ProfileSpecificationCreate
    ) -> ProfilSpec:
        obj = obj_in.model_dump()
        obj["product_id"] = product_id
        obj_db = ProfilSpec(**obj)
        db.add(obj_db)
        await db.commit()
        await db.refresh(obj_db)
        return obj_db


profil_specification = CRUDProfilSpcefication(ProfilSpec)
