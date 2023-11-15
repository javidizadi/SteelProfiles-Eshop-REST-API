from contextlib import asynccontextmanager

from decouple import config
from fastapi import FastAPI

import api.api_v1.api as api
from database.session import engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await engine.dispose()


app = FastAPI(lifespan=lifespan)
PROJECT_NAME = str(config("PROJECT_NAME"))

app.include_router(api.api_router, prefix=f"/{config('API_VERSION')}")
