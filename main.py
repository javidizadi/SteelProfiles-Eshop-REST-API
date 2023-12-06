from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import api.api_v1.api as api
from core.config import settings
from database.session import engine
from utils.otp import OTPDBService

otp_db_service = OTPDBService(settings.REDIS_OTP_URL)


@asynccontextmanager
async def lifespan(app: FastAPI):
    otp_db_service.connect()
    yield
    await otp_db_service.close()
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
