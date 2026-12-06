"""Kullanıcı şemaları."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserRead(BaseModel):
    """Cevapta dönen kullanıcı. Şifre asla dönmez."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    email: str
    full_name: str
    role: str


class UserCreate(BaseModel):
    """POST /auth/register isteği."""

    full_name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=6, max_length=128)


class UserUpdate(BaseModel):
    """PATCH /users/me isteği. Yalnızca gönderilen alanlar değişir."""

    full_name: str | None = Field(default=None, min_length=2, max_length=100)


class RoleUpdate(BaseModel):
    """PATCH /users/{id}/role isteği."""

    role: Literal["member", "admin"]
