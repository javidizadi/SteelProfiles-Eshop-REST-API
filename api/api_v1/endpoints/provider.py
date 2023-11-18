from typing import Annotated, Any, List

from fastapi import APIRouter, Depends, HTTPException, Path, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

import crud
import schemas
from api import deps

router = APIRouter()


@router.get(
    "/",
    response_model=List[schemas.Provider],
)
async def get_providers(
    limit: Annotated[int, Query(ge=0)] = 100,
    offset: Annotated[int, Query(ge=0)] = 0,
    db: AsyncSession = Depends(deps.get_db),
) -> Any:
    return await crud.provider.get_multi(db=db, limit=limit, skip=offset)


@router.get(
    "/{provider_id}",
    response_model=schemas.Provider,
)
async def get_provider_by_id(
    provider_id: Annotated[int, Path(ge=1)],
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Get provider by ID
    """
    provider_db = await crud.provider.get(db=db, id=provider_id)
    if not provider_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Provider not found."
        )
    return provider_db


@router.post(
    "/",
    dependencies=[Depends(deps.get_current_active_superuser)],
    response_model=schemas.Provider,
)
async def create_provider(
    provider_in: schemas.ProviderCreate,
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Create new provider
    """
    return await crud.provider.create(db=db, obj_in=provider_in)


@router.patch(
    "/{provider_id}",
    dependencies=[Depends(deps.get_current_active_superuser)],
    response_model=schemas.Provider,
)
async def update_provider(
    provider_id: Annotated[int, Path(ge=1)],
    provider_in: schemas.ProviderUpdate,
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Update a provider by ID
    """
    provider_db = await crud.provider.get(db, id=provider_id)

    if not provider_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Provider not found."
        )

    return await crud.provider.update(
        db=db, db_obj=provider_db, obj_in=provider_in
    )


@router.delete(
    "/{provider_id}",
    dependencies=[Depends(deps.get_current_active_superuser)],
    response_model=schemas.Provider,
)
async def delete_provider(
    provider_id: Annotated[int, Path(ge=1)],
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Delete provider by ID
    """
    provider_db = await crud.provider.get(db, id=provider_id)
    if not provider_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Provider not found."
        )
    return await crud.provider.delete(db=db, id=provider_id)
