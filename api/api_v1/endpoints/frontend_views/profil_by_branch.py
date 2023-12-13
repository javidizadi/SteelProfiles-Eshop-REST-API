from typing import Annotated, List

from fastapi import APIRouter, Depends, Path, Query
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from api import deps
from models.product import Product
from models.views.profil_view import ProfilByBranchView

router = APIRouter()


class ProfilByBranchOut(BaseModel):
    product_id: int
    length_cm: float
    width_cm: float
    thickness_mm: float
    price_by_branch_rial: float | None
    branch_length_m: float
    branch_mass_kg: float
    provider: str


@router.get("/", response_model=List[ProfilByBranchOut])
async def get_products(
    limit: Annotated[int, Query(gt=0)] = 100,
    skip: Annotated[int, Query(ge=0)] = 0,
    db: AsyncSession = Depends(deps.get_db),
):
    q = (
        select(ProfilByBranchView)
        .limit(limit)
        .offset(skip)
        .join(Product, ProfilByBranchView.product_id == Product.id)
        .filter(Product.is_active.__eq__(True))
    )
    return list((await db.scalars(q)).all())


@router.get("/{id}", response_model=ProfilByBranchOut)
async def get_product_by_id(
    id: Annotated[int, Path(ge=0)], db: AsyncSession = Depends(deps.get_db)
):
    q = select(ProfilByBranchView).where(ProfilByBranchView.id == id)
    return await db.scalar(q)
