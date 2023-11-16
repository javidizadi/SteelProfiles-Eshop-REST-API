from typing import Annotated, Any

from decouple import config
from fastapi import APIRouter, Body, Depends, HTTPException, Query, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

import crud
import models
import schemas
from api import deps
from core import security
from schemas.user import PHONE_REGEX, STRONG_PASSWORD_REGEX
from utils import sms_api
from utils.otp import OTP_LENGTH, generate_otp, verify_otp

router = APIRouter()

PROJECT_NAME = str(config("PROJECT_NAME"))
OTP_SMS_TEMPLATE = f"""
{PROJECT_NAME}
کد: otp_code
"""

OTP_TYPE = Annotated[str, Body(pattern=rf"^\d{{{OTP_LENGTH}}}$")]


@router.post(
    "/signup", response_model=schemas.User, status_code=status.HTTP_201_CREATED
)
async def signup(
    user_in: schemas.UserCreate, db: AsyncSession = Depends(deps.get_db)
):
    """
    Signup user and return user detail if done.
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


@router.post("/login/access-token", response_model=schemas.Token)
async def login_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(deps.get_db),
) -> Any:
    """
    Login using phone and password
    """
    user = await crud.user.authenticate(
        db, phone=form_data.username, password=form_data.password
    )
    if not user:
        raise HTTPException(
            status_code=400, detail="Incorrect phone or password."
        )
    elif not crud.user.is_active(user):
        raise HTTPException(status_code=400, detail="Inactive user.")

    return schemas.Token(
        access_token=security.create_jwt(user.id), token_type="bearer"
    )


@router.post("/login/otp", response_model=schemas.Token)
async def login_otp(
    otp: OTP_TYPE,
    phone: Annotated[str, Body(pattern=PHONE_REGEX)],
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Login using OTP
    """
    if verify_otp(key=phone, otp=otp):
        user = await crud.user.get_by_phone(db=db, phone=phone)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found.",
            )
        return schemas.Token(
            access_token=security.create_jwt(user.id), token_type="bearer"
        )
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid phone or OTP code.",
        )


@router.post("/otp-request")
async def otp_request(
    phone: Annotated[str, Query(pattern=PHONE_REGEX)],
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Request for OTP code
    """
    user = await crud.user.get_by_phone(db=db, phone=phone)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found.",
        )
    otp_code = generate_otp(phone)
    sms_api.send(
        phone=phone, content=OTP_SMS_TEMPLATE.replace("otp_code", otp_code)
    )
    # TODO review after create API
    return "OTP code sent successfully."


@router.post("/active-account", response_model=schemas.User)
async def active_account(
    phone: Annotated[str, Body(pattern=PHONE_REGEX)],
    otp: OTP_TYPE,
    db: AsyncSession = Depends(deps.get_db),
):
    """
    Active account using OTP
    """
    if verify_otp(key=phone, otp=otp):
        user = await crud.user.get_by_phone(db=db, phone=phone)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found.",
            )
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid OTP code."
        )

    await crud.user.update(db=db, db_obj=user, obj_in={"is_active": True})
    return "Account activated."


@router.post("/reset-password")
async def reset_password(
    otp_code: OTP_TYPE,
    phone: Annotated[str, Body(pattern=PHONE_REGEX)],
    new_password: Annotated[str, Body(min_length=8)],
    db: AsyncSession = Depends(deps.get_db),
):
    """Resets password"""
    if not STRONG_PASSWORD_REGEX.match(new_password):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Your password is not strong enough.",
        )

    if verify_otp(phone, otp_code):
        current_user = await crud.user.get_by_phone(db=db, phone=phone)
        if current_user:
            await crud.user.update(
                db=db,
                db_obj=current_user,
                obj_in=schemas.UserUpdate(password=new_password),
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid phone or OTP code.",
            )
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid phone or OTP code.",
        )
    return "Password reset successfully."


@router.post("/login/test-token", response_model=schemas.User)
async def test_token(
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Test access token
    """
    return current_user
