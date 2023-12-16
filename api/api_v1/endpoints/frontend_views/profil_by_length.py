from typing import Annotated, List

from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from api import deps
from crud import crud_profil_by_length_view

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
    return await crud_profil_by_length_view.profil_by_length.get_multi(
        db=db, skip=skip, limit=limit
    )
