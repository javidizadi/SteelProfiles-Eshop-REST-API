from typing import Any, Dict, List, Optional, Union

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from crud.base import CRUDBase
from models.shipment_address import ShipmentAddress
from schemas.shipment_address import (ShipmentAddressCreate,
                                      ShipmentAddressUpdate)


class CRUDShipmentAddress(
    CRUDBase[ShipmentAddress, ShipmentAddressCreate, ShipmentAddressUpdate]
):
    async def get(
        self, db: AsyncSession, *, user_id: Any | None = None, id: Any
    ) -> Optional[ShipmentAddress]:
        if user_id is not None:
            q = select(ShipmentAddress.id).filter(
                ShipmentAddress.user_id == user_id
            )

            user_id = await db.scalar(q)

            if user_id is None:
                return None

        return await super().get(db, id=id)

    async def get_multi(
        self,
        db: AsyncSession,
        *,
        user_id: Any | None = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[ShipmentAddress]:
        q = select(ShipmentAddress).limit(limit).offset(skip)

        if user_id is not None:
            q = q.filter(ShipmentAddress.user_id == user_id)

        return list((await db.scalars(q)).all())

    async def create(
        self, db: AsyncSession, *, user_id: Any, obj_in: ShipmentAddressCreate
    ) -> ShipmentAddress:
        obj = obj_in.model_dump()
        obj["user_id"] = user_id
        obj_db = ShipmentAddress(**obj)
        db.add(obj_db)
        await db.commit()
        await db.refresh(obj_db)
        return obj_db

    async def update(
        self,
        db: AsyncSession,
        *,
        new_user_id: Any | None = None,
        db_obj: ShipmentAddress,
        obj_in: Union[ShipmentAddressUpdate, Dict[str, Any]]
    ) -> ShipmentAddress:
        if isinstance(obj_in, ShipmentAddressUpdate):
            obj_in = obj_in.model_dump()

        if new_user_id is not None:
            obj_in.update({"user_id": new_user_id})

        return await super().update(db, db_obj=db_obj, obj_in=obj_in)


shipment_address = CRUDShipmentAddress(ShipmentAddress)
