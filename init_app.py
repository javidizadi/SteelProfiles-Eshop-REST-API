from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from core.config import settings
from models.category import Category


async def initialize_app(db: AsyncSession):
    await create_default_categories(db)


async def create_default_categories(db: AsyncSession):
    default_categories_id_list = [
        category.value for category in settings.CATEGORIES
    ]

    q = select(Category.id).filter(Category.id.in_(default_categories_id_list))
    existing_categories = (await db.scalars(q)).all()

    categories_to_create = [
        Category(
            **{
                "id": category.value,
                "name": category.name.lower(),
            }
        )
        for category in settings.CATEGORIES
        if category.value not in existing_categories
    ]

    if len(categories_to_create) > 0:
        db.add_all(categories_to_create)
        await db.commit()
