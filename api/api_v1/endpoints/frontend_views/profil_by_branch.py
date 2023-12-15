from typing import Annotated, List

from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from api import deps
from crud import crud_profil_by_branch_view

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
    return await crud_profil_by_branch_view.profil_by_branch.get_multi(
        db=db, limit=limit, skip=skip
    )
