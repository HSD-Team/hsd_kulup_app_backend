"""Uygulamanın giriş noktası: FastAPI nesnesi burada kurulur ve router'lar eklenir."""

import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.routers import announcements, auth, events, health, showcase, users
from app.core.config import settings
from app.services.errors import (
    BusinessRuleError,
    ConflictError,
    InvalidCredentialsError,
    NotFoundError,
)

logging.basicConfig(level=logging.INFO)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    # yield'dan önceki kısım uygulama açılırken bir kez çalışır.
    # KB14 görevi: Firebase burada başlatılacak (bkz. services/notification_service.py).
    yield
    # yield'dan sonraki kısım uygulama kapanırken çalışır.


app = FastAPI(title=settings.app_name, lifespan=lifespan)

# Mobil uygulama Chrome'da (Flutter web) çalışırken tarayıcı başka adresteki API'ye
# ancak bu izinle istek atabilir. Android ve iOS uygulamaları için gerekmez.
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Service katmanının hataları burada HTTP cevabına çevrilir.
# Alt sınıflar da yakalanır: EventNotFoundError → NotFoundError handler'ı → 404.
@app.exception_handler(NotFoundError)
async def not_found_handler(request: Request, exc: NotFoundError) -> JSONResponse:
    return JSONResponse(status_code=404, content={"detail": str(exc)})


@app.exception_handler(ConflictError)
async def conflict_handler(request: Request, exc: ConflictError) -> JSONResponse:
    return JSONResponse(status_code=409, content={"detail": str(exc)})


@app.exception_handler(BusinessRuleError)
async def business_rule_handler(request: Request, exc: BusinessRuleError) -> JSONResponse:
    return JSONResponse(status_code=400, content={"detail": str(exc)})


@app.exception_handler(InvalidCredentialsError)
async def invalid_credentials_handler(
    request: Request, exc: InvalidCredentialsError
) -> JSONResponse:
    return JSONResponse(
        status_code=401, content={"detail": str(exc)}, headers={"WWW-Authenticate": "Bearer"}
    )


app.include_router(health.router)
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(showcase.router)
app.include_router(events.router)
app.include_router(announcements.router)
