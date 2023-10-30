from sqlalchemy.ext.declarative import declarative_base
from decouple import config
from databases import Database

_database_url = f"postgresql+asyncpg://\
{config('DB_USERNAME')}:\
{config('DB_PASSWORD')}@\
{config('DB_IP')}:\
{config('DB_PORT')}/\
{config('DB_NAME')}"

db = Database(_database_url)

TableBase = declarative_base()
