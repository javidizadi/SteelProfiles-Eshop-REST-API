from typing import Annotated, Any, List

from fastapi import APIRouter, Body, Depends, HTTPException, Path, status
from sqlalchemy.ext.asyncio import AsyncSession

import crud
import models
import schemas
from api import deps

router = APIRouter()

USER_ID_TYPE = Annotated[int, Path(ge=0)]


@router.get("/me", response_model=schemas.User)
def read_user_me(
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get current user.
    """
    return current_user


@router.post(
    "/", response_model=schemas.User, status_code=status.HTTP_201_CREATED
)
async def signup(
    user_in: schemas.UserCreate, db: AsyncSession = Depends(deps.get_db)
):
    """
    Signup user.
    """
    user = await crud.user.get_by_phone(db, phone=user_in.phone)
    if user:
        raise HTTPException(
            status_code=400,
            detail="Phone already exists in the system",
        )

    user_in.model_dump()
    user = await crud.user.create(db, obj_in=user_in)
    return user


@router.patch(
    "/",
    response_model=schemas.User,
)
async def update_user(
    user_in: schemas.UserUpdate,
    user: models.User = Depends(deps.get_current_active_user),
    db: AsyncSession = Depends(deps.get_db),
) -> Any:
    """
    Partial update user
    """
    return await crud.user.update(db=db, db_obj=user, obj_in=user_in)


@router.delete(
    "/",
    response_model=schemas.User,
)
async def remove_user(
    user: models.User = Depends(deps.get_current_active_user),
    db: AsyncSession = Depends(deps.get_db),
) -> Any:
    """
    Remove user
    """
    return await crud.user.delete(db=db, id=user.id)


@router.get(
    "/",
    dependencies=[Depends(deps.get_current_active_superuser)],
    response_model=List[schemas.User],
)
async def get_users(
    db: AsyncSession = Depends(deps.get_db),
    limit: Annotated[int, Body(ge=0)] = 100,
    skip: Annotated[int, Body(ge=0)] = 0,
) -> Any:
    """
    Return users list
    """
    return await crud.user.get_multi(db, limit=limit, skip=skip)


@router.get(
    "/{user_id}",
    dependencies=[Depends(deps.get_current_active_superuser)],
    response_model=schemas.User,
)
async def read_user_by_id(
    user_id: USER_ID_TYPE,
    db: AsyncSession = Depends(deps.get_db),
) -> Any:
    """
    Get specific user by id.
    """
    user = await crud.user.get(db, id=user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found."
        )
    return user


@router.delete(
    "/{user_id}",
    dependencies=[Depends(deps.get_current_active_superuser)],
    response_model=schemas.User,
)
async def remove_user_by_id(
    user_id: USER_ID_TYPE, db: AsyncSession = Depends(deps.get_db)
) -> Any:
    """
    Remove user by id
    """
    user = await crud.user.get(db=db, id=user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found."
        )
    return await crud.user.delete(db=db, id=user_id)


@router.patch(
    "/{user_id}",
    dependencies=[Depends(deps.get_current_active_superuser)],
    response_model=schemas.UserUpdate,
)
async def update_user_by_id(
    user_id: USER_ID_TYPE,
    user_in: schemas.UserInDB,
    db: AsyncSession = Depends(deps.get_db),
) -> Any:
    """
    Update user by id
    """
    user = await crud.user.get(db=db, id=user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found."
        )
    return await crud.user.update(
        db=db,
        db_obj=user,
        obj_in=user_in.model_dump(exclude_unset=True, exclude_none=True),
    )
