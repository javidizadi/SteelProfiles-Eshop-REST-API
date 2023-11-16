from typing import Any, Dict, List, Optional, Union

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from core.security import hash_password, verify_password
from crud.base import CRUDBase
from models.user import User
from schemas.user import UserCreate, UserUpdate


class CRUDUser(CRUDBase[User, UserCreate, UserUpdate]):
    def is_active(self, user: User) -> bool:
        return user.is_active

    def is_superuser(self, user: User) -> bool:
        return user.is_superuser

    async def get_by_phone(
        self, db: AsyncSession, phone: str
    ) -> Optional[User]:
        user_id = await db.scalar(select(User.id).where(User.phone == phone))
        if user_id is None:
            return None
        return await super().get(db=db, id=user_id)

    async def authenticate(
        self, db: AsyncSession, phone: str, password: str
    ) -> Optional[User]:
        user = await self.get_by_phone(db, phone)
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user

    async def get(self, db: AsyncSession, id: Any) -> Optional[User]:
        user = await super().get(db, id)
        if not user:
            return None
        if user.is_deleted:
            return None
        return user

    async def get_multi(
        self, db: AsyncSession, *, skip: int = 0, limit: int = 100
    ) -> List[User]:
        result = await db.scalars(
            select(User)
            .where(User.is_deleted.__eq__(False))
            .limit(limit)
            .offset(skip)
        )
        return list(result.all())

    async def create(self, db: AsyncSession, *, obj_in: UserCreate) -> User:
        db_obj = User(
            full_name=obj_in.full_name,
            phone=obj_in.phone,
            email=obj_in.email,
            hashed_password=hash_password(obj_in.password),
        )  # type: ignore
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def update(
        self,
        db: AsyncSession,
        *,
        db_obj: User,
        obj_in: Union[UserUpdate, Dict[str, Any]]
    ) -> User:
        if not isinstance(obj_in, dict):
            obj_in = obj_in.model_dump()
            keys_to_remove = [
                key
                for key, value in obj_in.items()
                if value is None or value == ""
            ]
            for key in keys_to_remove:
                del obj_in[key]

        if obj_in.get("password") is not None:
            obj_in["hashed_password"] = hash_password(obj_in["password"])
            del obj_in["password"]

        return await super().update(db, db_obj=db_obj, obj_in=obj_in)

    async def delete(self, db: AsyncSession, *, id: int) -> Optional[User]:
        user = await super().get(db, id)
        if user:
            update_data = {"is_deleted": True}
            result = await super().update(db, db_obj=user, obj_in=update_data)
            return result


user = CRUDUser(User)
