from typing import Annotated, List

from fastapi import (
    APIRouter,
    Body,
    Depends,
    HTTPException,
    Path,
    Query,
    status,
)
from sqlalchemy.ext.asyncio import AsyncSession

import crud
import schemas
from api import deps

router = APIRouter()

_NOT_FOUND = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail="The desired specifications not found.",
)
_ALREADY_EXISTS = HTTPException(
    status_code=status.HTTP_400_BAD_REQUEST,
    detail="The desired product currently has specifications.",
)


@router.get("/", response_model=List[schemas.ProfilSpecsByLength])
async def get_profils_spces(
    limit: Annotated[int, Query(ge=0)] = 100,
    offset: Annotated[int, Query(ge=0)] = 0,
    db: AsyncSession = Depends(deps.get_db),
):
    return await crud.profil_specs_by_length.get_multi(
        db=db, limit=limit, skip=offset
    )


@router.get("/{product_id}", response_model=schemas.ProfilSpecsByLength)
async def get_profil_spces_by_product_id(
    product_id: Annotated[int, Path(ge=1)],
    db: AsyncSession = Depends(deps.get_db),
):
    result = await crud.profil_specs_by_length.get_by_product_id(
        db=db, product_id=product_id
    )
    if not result:
        raise _NOT_FOUND
    return result


@router.post(
    "/",
    response_model=schemas.ProfilSpecsByLength,
    dependencies=[Depends(deps.get_current_active_superuser)],
)
async def create_profil_spces(
    profil_specification_in: schemas.ProfilSpecsByLengthCreate,
    product_id: Annotated[int | None, Body(gt=0)] = None,
    db: AsyncSession = Depends(deps.get_db),
):
    if product_id is not None:
        existing = await crud.profil_specs_by_length.get_by_product_id(
            db=db, product_id=product_id
        )
        if existing:
            raise _ALREADY_EXISTS
    return await crud.profil_specs_by_length.create(
        db=db, product_id=product_id, obj_in=profil_specification_in
    )


@router.patch(
    "/{id}",
    response_model=schemas.ProfilSpecsByLength,
    dependencies=[Depends(deps.get_current_active_superuser)],
)
async def patch_profil_spces(
    id: Annotated[int, Path(gt=0)],
    obj_in: schemas.ProfilSpecsByLengthUpdate,
    new_product_id: Annotated[int | None, Body(gt=0)] = None,
    db: AsyncSession = Depends(deps.get_db),
):
    if new_product_id is not None:
        existing = await crud.profil_specs_by_length.get_by_product_id(
            db, product_id=new_product_id
        )
        if existing:
            raise _ALREADY_EXISTS
    current_profil_specs = await crud.profil_specs_by_length.get(db=db, id=id)
    if not current_profil_specs:
        raise _NOT_FOUND
    return await crud.profil_specs_by_length.update(
        db=db,
        new_product_id=new_product_id,
        obj_in=obj_in,
        db_obj=current_profil_specs,
    )


@router.delete(
    "/{id}",
    response_model=schemas.ProfilSpecsByLength,
    dependencies=[Depends(deps.get_current_active_superuser)],
)
async def delete_profil_spces(
    id: Annotated[int, Path(gt=0)], db: AsyncSession = Depends(deps.get_db)
):
    exists = await crud.profil_specs_by_length.get(db=db, id=id)
    if not exists:
        raise _NOT_FOUND
    return await crud.profil_specs_by_length.delete(db=db, id=id)
