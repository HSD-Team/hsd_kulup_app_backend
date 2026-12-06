"""Giriş ve kayıt uç noktaları."""

from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm

from app.api.deps import AuthServiceDep
from app.schemas.auth import Token
from app.schemas.user import UserCreate, UserRead

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=Token)
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], service: AuthServiceDep) -> Token:
    """Form ile gelen e-posta (username alanı) ve şifreyi kontrol eder, token döndürür."""
    return Token(access_token=service.login(form.username, form.password))


@router.post("/register", response_model=UserRead, status_code=201)
def register(data: UserCreate, service: AuthServiceDep) -> UserRead:
    """Yeni üye kaydı. KB1 görevine kadar sahte veri döner."""
    return service.register(data)
