from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from core.config import settings

engine = create_async_engine(settings.SQL_ALCHEMY_DB_URL.__str__(), echo=True)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)
