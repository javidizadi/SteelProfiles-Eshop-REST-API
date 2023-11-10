from decouple import config
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

_database_url = f"postgresql+asyncpg://\
{config('DB_USERNAME')}:\
{config('DB_PASSWORD')}@\
{config('DB_IP')}:\
{config('DB_PORT')}/\
{config('DB_NAME')}"

engine = create_async_engine(_database_url, echo=True)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)
