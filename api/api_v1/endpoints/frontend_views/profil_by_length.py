from typing import Annotated, List

from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from api import deps
from models.views.profil_view import ProfilByLengthView

router = APIRouter()


class ProfilByLengthOut(BaseModel):
    product_id: int
    length_cm: float
    width_cm: float
    thickness_mm: float
    price_by_one_kg_rial: float | None
    linear_density_kg_m: float
    provider: str


@router.get("/", response_model=List[ProfilByLengthOut])
async def get_products(
    limit: Annotated[int, Query(gt=0)] = 100,
    skip: Annotated[int, Query(ge=0)] = 0,
    db: AsyncSession = Depends(deps.get_db),
):
    q = select(ProfilByLengthView).limit(limit).offset(skip)
    return list((await db.scalars(q)).all())
