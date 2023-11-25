from decouple import config
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

_database_url = str(config("SQL_ALCHEMY_DB_URL"))

engine = create_async_engine(_database_url, echo=True)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)
