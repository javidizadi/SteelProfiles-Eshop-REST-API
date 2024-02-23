from datetime import timedelta
from typing import Any, Dict, List, Optional, Union

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import and_, case, func, or_, select

from crud.base import CRUDBase
from models.order import Order, Order_Status
from models.payment import Payment, Payment_Status
from schemas.order import OrderCreate, OrderUpdate


class CRUDOrder(CRUDBase[Order, OrderCreate, OrderUpdate]):
    async def create(
        self,
        db: AsyncSession,
        *,
        obj_in: OrderCreate,
        user_id: Any,
        address_id: int | None = None
    ) -> Order:
        obj = obj_in.model_dump()
        obj["user_id"] = user_id
        if address_id is not None:
            obj["address_id"] = address_id
        obj_db = Order(**obj)
        db.add(obj_db)
        await db.commit()
        await db.refresh(obj_db)
        return obj_db

    async def get(
        self, db: AsyncSession, *, user_id: Any | None = None, id: Any
    ) -> Optional[Order]:
        if user_id is not None:
            q = select(Order.id).where(Order.user_id == user_id)
            id = await db.scalar(q)
            if id is None:
                return None
        return await super().get(db, id=id)

    async def get_multi(
        self,
        db: AsyncSession,
        *,
        user_id: Any | None = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[Order]:
        q = select(Order).limit(limit).offset(skip)

        if user_id is not None:
            q = q.filter(Order.user_id == user_id)

        return list((await db.scalars(q)).all())

    async def update(
        self,
        db: AsyncSession,
        *,
        new_user_id: Any | None = None,
        new_address_id: Any | None = None,
        db_obj: Order,
        obj_in: Union[OrderUpdate, Dict[str, Any]]
    ) -> Order:
        if isinstance(obj_in, OrderUpdate):
            obj_in = obj_in.model_dump(exclude_unset=True)
        if new_user_id is not None:
            obj_in["user_id"] = new_user_id
        if new_address_id is not None:
            obj_in["address_id"] = new_address_id
        return await super().update(db, db_obj=db_obj, obj_in=obj_in)

    # check the order payable
    # order_status is Notpaid, total price not null
    # order begin still not paid or failed payment
    # not exists pending payment with creation time under 15 minutes
    async def is_payable(
        self, db: AsyncSession, order_id: int, user_id: Any
    ) -> bool:
        check_order_payable_query = (
            select(Order.id)
            .filter(Order.id.__eq__(order_id))
            .filter(Order.user_id.__eq__(user_id))
            .filter(Order.total_price_rial.is_not(None))
            .filter(Order.order_status.__eq__(Order_Status.NotPaid))
            .as_scalar()
            .cte()
        )

        q = select(
            case(
                (
                    select(check_order_payable_query).as_scalar().is_(None),
                    -1,
                ),
                else_=(
                    select(Payment.id)
                    .join(Order, Order.payment_id.__eq__(Payment.id))
                    .filter(
                        Order.id.__eq__(
                            select(check_order_payable_query).as_scalar()
                        )
                    )
                    .filter(
                        or_(
                            Payment.status.__eq__(Payment_Status.Done),
                            and_(
                                Payment.status.__eq__(Payment_Status.Pending),
                                select(
                                    func.now()
                                    - select(Payment.updated_at).as_scalar()
                                )
                                .as_scalar()
                                .__lt__(timedelta(minutes=15)),
                            ),
                        )
                    ),
                ),
            )
        )
        return await db.scalar(q) is None


order = CRUDOrder(Order)
