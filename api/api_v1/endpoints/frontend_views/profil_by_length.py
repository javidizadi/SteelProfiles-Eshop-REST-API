from typing import Annotated, List

from fastapi import APIRouter, Depends, Path, Query
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from api import deps
from models.product import Product
from models.views.profil_view import ProfilByLengthView

router = APIRouter()


class ProfilByLengthOut(BaseModel):
    product_id: int
    length_cm: float
    width_cm: float
    thickness_mm: float
    price_each_m_rial: float | None
    linear_density_kg_m: float
    provider: str


@router.get("/", response_model=List[ProfilByLengthOut])
async def get_products(
    limit: Annotated[int, Query(gt=0)] = 100,
    skip: Annotated[int, Query(ge=0)] = 0,
    db: AsyncSession = Depends(deps.get_db),
):
    q = (
        select(ProfilByLengthView)
        .limit(limit)
        .offset(skip)
        .join(Product, ProfilByLengthView.product_id == Product.id)
        .filter(Product.is_active.__eq__(True))
    )
    return list((await db.scalars(q)).all())


@router.get("/{id}", response_model=ProfilByLengthOut)
async def get_product_by_id(
    id: Annotated[int, Path(ge=0)], db: AsyncSession = Depends(deps.get_db)
):
    q = select(ProfilByLengthView).where(ProfilByLengthView.id == id)
    return await db.scalar(q)
