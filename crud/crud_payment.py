from typing import Any, List

from sqlalchemy import insert, select
from sqlalchemy.ext.asyncio import AsyncSession

from crud.base import CRUDBase
from models import CustomOrderPayment, OrderPayment, Payment, Payment_Status
from schemas.payment import PaymentCreate, PaymentUpdate


class CRUDPayment(CRUDBase[Payment, PaymentCreate, PaymentUpdate]):
    async def get_multi(
        self,
        db: AsyncSession,
        *,
        skip: int = 0,
        limit: int = 100,
        order_id: int | None = None,
        custom_order_id: int | None = None,
        payment_status: Payment_Status | None = None,
        min_price_rial: int | None = None,
        max_price_rial: int | None = None,
        user_id: int | None = None,
    ) -> List[Payment]:
        q = select(Payment).limit(limit).offset(skip)

        if order_id is not None:
            q = q.join(
                OrderPayment, Payment.id == OrderPayment.payment_id
            ).filter(OrderPayment.order_id == order_id)
        elif custom_order_id is not None:
            q = q.join(
                CustomOrderPayment,
                Payment.id == CustomOrderPayment.payment_id,
            ).filter(CustomOrderPayment.custom_order_id == custom_order_id)

        if min_price_rial is not None:
            q = q.filter(Payment.price_rial.__ge__(min_price_rial))

        if max_price_rial is not None:
            q = q.filter(Payment.price_rial.__le__(max_price_rial))

        if user_id is not None:
            q = q.filter(Payment.user_id.__eq__(user_id))

        if payment_status is not None:
            q = q.filter(Payment.status.__eq__(payment_status))

        return list((await db.scalars(q)).all())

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
            association_table=OrderPayment,
            parent_id=order_id,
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
            association_table=CustomOrderPayment,
            parent_id=custom_order_id,
            user_id=user_id,
        )

    async def __create_payment(
        self,
        db: AsyncSession,
        obj_in: PaymentCreate,
        association_table: Any,
        parent_id: int,
        user_id: int,
    ) -> Payment:
        payment_table_values = obj_in.model_dump(exclude_unset=True)
        payment_table_values["user_id"] = user_id

        payment_insert_q = (
            insert(Payment).values(payment_table_values).returning(Payment.id)
        ).cte()

        match association_table.__name__:
            case OrderPayment.__name__:
                parent_id_property_name = OrderPayment.order_id.key
            case CustomOrderPayment.__name__:
                parent_id_property_name = (
                    CustomOrderPayment.custom_order_id.key
                )
            case _:
                raise NotImplementedError(
                    "This association table isn't defined."
                )

        insert_into_association_tbl_q = (
            insert(association_table)
            .values(
                payment_id=select(payment_insert_q),
                **{parent_id_property_name: parent_id},
            )
            .returning(select(payment_insert_q).scalar_subquery())
        )

        created_payment_record_id = await db.scalar(
            insert_into_association_tbl_q
        )
        await db.commit()

        payment_db_obj = await super().get(db, id=created_payment_record_id)
        if not payment_db_obj:
            raise Exception("Failed to return payment record.")

        return payment_db_obj

    async def check_pending_payment_for_order(
        self,
        db: AsyncSession,
        order_id: int,
    ) -> bool:
        return await self.__check_pending_payment(
            db, association_table=OrderPayment, id=order_id
        )

    async def check_pending_payment_for_custom_order(
        self,
        db: AsyncSession,
        custom_order_id: int,
    ) -> bool:
        return await self.__check_pending_payment(
            db, association_table=CustomOrderPayment, id=custom_order_id
        )

    async def __check_pending_payment(
        self, db: AsyncSession, association_table: Any, id: int
    ) -> bool:
        match association_table.__name__:
            case OrderPayment.__name__:
                parent_id_property_name = OrderPayment.order_id.key
            case CustomOrderPayment.__name__:
                parent_id_property_name = (
                    CustomOrderPayment.custom_order_id.key
                )
            case _:
                raise NotImplementedError(
                    "This association table isn't defined."
                )

        q = (
            select(Payment.status)
            .select_from(association_table)
            .join(Payment, Payment.id == association_table.payment_id)
            .where(
                getattr(association_table, parent_id_property_name)
                .__eq__(id)
                .__and__(Payment.status.__eq__(Payment_Status.Pending))
            )
        )

        return await db.scalar(q) is not None


payment = CRUDPayment(Payment)
