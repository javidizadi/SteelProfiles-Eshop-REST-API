from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import api.api_v1.api as api
from core.config import settings
from database.session import AsyncSessionLocal, engine
from init_app import initialize_app
from utils.cart import cart_service
from utils.otp import otp_db_service
from utils.zarinpal import zarinpal_payment_gateway_service


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with AsyncSessionLocal.begin() as conn:
        await initialize_app(conn)
    cart_service.connect()
    otp_db_service.connect()
    zarinpal_payment_gateway_service.init()
    yield
    await zarinpal_payment_gateway_service.dispose()
    await otp_db_service.close()
    await cart_service.close()
    await engine.dispose()


app = FastAPI(lifespan=lifespan, docs_url=None, redoc_url=None)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(api.api_router, prefix=f"/{settings.API_VERSION}")
