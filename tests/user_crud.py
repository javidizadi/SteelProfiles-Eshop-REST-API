from asyncio import get_event_loop
from databases import Database

from sqlalchemy.log import logging
from models.user import User, Roles
from crud.user import UserCrud
from sqlalchemy import delete, select
from decouple import config
import pytest

pytest_plugins = ('pytest_asyncio')

_database_url = f"postgresql+asyncpg://\
{config('DB_USERNAME')}:\
{config('DB_PASSWORD')}@\
{config('DB_IP')}:\
{config('DB_PORT')}/\
{config('DB_NAME')}"
db = Database(_database_url)


testMaterial = {
    'phone': '09031112322',
    'role': Roles.User,
    'first_name': 'javid',
    'last_name': 'izadi',
    'email': 'id.asdasddi1384@gmail.com',
    'hashed_password': "33333333333333333333333333333333333333333333333333333\
333333333333333333333333333333333333333"
}
testMaterial2 = {
    'phone': '09031112342',
    'role': Roles.Admin,
    'first_name': 'javad',
    'last_name': None,
    'email': 'id.asdasdddi1384@gmail.com',
    'hashed_password': 'ppppppdppppppppppppppppppppppp\
pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp',
    'is_active': False
}


def setup_function():
    logger = logging.getLogger('databases')
    logger.setLevel(logging.DEBUG)
    handler = logging.StreamHandler()
    formatter = logging.Formatter('%(levelname)s [%(name)s]: %(message)s')
    handler.setFormatter(formatter)

    logger.addHandler(handler)
    loop = get_event_loop()
    loop.run_until_complete(db.connect())


def teardown_function():
    loop = get_event_loop()
    loop.run_until_complete(db.disconnect())


@pytest.mark.dependency()
@pytest.mark.asyncio
async def test_create_user():
    async with db.transaction(force_rollback=True):
        user_crud = UserCrud(db)
        created_user = await user_crud.create_user(testMaterial)
        fetched_user = await db.fetch_one(select(User.id).where(User.id.__eq__(created_user.id)))
    assert fetched_user is not None


@pytest.mark.dependency(depends=['test_create_user'])
@pytest.mark.asyncio
async def test_update_user():
    async with db.transaction(force_rollback=True):
        user_crud = UserCrud(db)
        created_user = await user_crud.create_user(testMaterial)
        updated_user = await user_crud.update_user(created_user.id, testMaterial2)
        updated_user = dict(updated_user)
        test_done = True
        for key in testMaterial2.keys():
            if updated_user[key] != testMaterial2[key]:
                if testMaterial2[key] is not None:
                    test_done = False
    assert test_done


@pytest.mark.dependency(depends=['test_create_user'])
@pytest.mark.asyncio
async def test_delete_user():
    async with db.transaction(force_rollback=True):
        user_crud = UserCrud(db)
        created_user = await user_crud.create_user(testMaterial)
        a = await user_crud.delete_user_by_id(created_user.id)
    assert a.id is created_user.id and a.is_deleted is True
