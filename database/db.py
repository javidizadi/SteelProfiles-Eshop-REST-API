from sqlalchemy.ext.declarative import declarative_base
from decouple import Config
from databases import Database

_database_url = f"postgresql+asyncpg://\
{Config('DB_USERNAME')}:\
{Config('DB_PASSWORD')}@\
{Config('DB_IP')}:\
{Config('DB_PORT')}/\
{Config('DB_NAME')}"

db = Database(_database_url)

TableBase = declarative_base()
