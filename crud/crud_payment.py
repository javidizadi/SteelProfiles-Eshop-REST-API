from typing import List

from sqlalchemy import insert, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from crud.base import CRUDBase
from database.base_class import Base
from models import Payment, Payment_Status
from models.custom_order import CustomOrder
from models.order import Order
from schemas.payment import PaymentCreate, PaymentUpdate


class CRUDPayment(CRUDBase[Payment, PaymentCreate, PaymentUpdate]):
    async def get_multi(
        self,
        db: AsyncSession,
        *,
        skip: int = 0,
        limit: int = 100,
        payment_status: Payment_Status | None = None,
        min_price_rial: int | None = None,
        max_price_rial: int | None = None,
        user_id: int | None = None,
        order_id: int | None = None,
        custom_order_id: int | None = None,
    ) -> List[Payment]:
        q = select(Payment).limit(limit).offset(skip)

        if order_id is not None:
            q = q.join(Order, Order.payment_id == Payment.id).filter(
                Order.id.__eq__(order_id)
            )
        elif custom_order_id is not None:
            q = q.join(
                CustomOrder, CustomOrder.payment_id == Payment.id
            ).filter(CustomOrder.id.__eq__(custom_order_id))

        if min_price_rial is not None:
            q = q.filter(Payment.price_rial.__ge__(min_price_rial))

        if max_price_rial is not None:
            q = q.filter(Payment.price_rial.__le__(max_price_rial))

        if user_id is not None:
            q = q.filter(Payment.user_id.__eq__(user_id))

        if payment_status is not None:
            q = q.filter(Payment.status.__eq__(payment_status))

        return list((await db.scalars(q)).all())

    async def get_by_authority(
        self, db: AsyncSession, authority: str
    ) -> Payment | None:
        return await db.scalar(
            select(Payment).where(Payment.authority.__eq__(authority))
        )

    async def create(
        self, db: AsyncSession, *, obj_in: PaymentCreate
    ) -> Payment:
        raise NotImplementedError()

    async def create_for_order(
        self,
        db: AsyncSession,
        *,
        obj_in: PaymentCreate,
        order_id: int,
        user_id: int,
    ) -> Payment:
        return await self.__create_payment(
            db,
            obj_in=obj_in,
            parent_id=order_id,
            parent_tbl=Order,
            user_id=user_id,
        )

    async def create_for_custom_order(
        self,
        db: AsyncSession,
        *,
        obj_in: PaymentCreate,
        custom_order_id: int,
        user_id: int,
    ) -> Payment:
        return await self.__create_payment(
            db,
            obj_in=obj_in,
            parent_id=custom_order_id,
            parent_tbl=CustomOrder,
            user_id=user_id,
        )

    async def __create_payment(
        self,
        db: AsyncSession,
        obj_in: PaymentCreate,
        parent_id: int,
        parent_tbl: type[Base],
        user_id: int,
    ) -> Payment:
        payment_table_values = obj_in.model_dump(exclude_unset=True)
        payment_table_values["user_id"] = user_id

        payment_insert_q = (
            insert(Payment).values(payment_table_values).returning(Payment.id)
        ).cte()

        parent_tbl_update_q = (
            update(parent_tbl)
            .where(getattr(parent_tbl, "id").__eq__(parent_id))
            .values(payment_id=select(payment_insert_q))
            .returning(select(payment_insert_q).scalar_subquery())
        )

        created_payment_record_id = await db.scalar(parent_tbl_update_q)

        payment_db_obj = await db.scalar(
            select(Payment).where(Payment.id.__eq__(created_payment_record_id))
        )
        if not payment_db_obj:
            await db.rollback()
            raise Exception("Failed to return payment record.")

        await db.commit()

        return payment_db_obj


payment = CRUDPayment(Payment)
