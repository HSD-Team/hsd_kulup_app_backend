"""Duyuru şemaları."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class AnnouncementRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    body: str
    created_at: datetime


class AnnouncementCreate(BaseModel):
    """POST /announcements isteği (yönetici)."""

    title: str = Field(min_length=3, max_length=120)
    body: str = Field(min_length=1, max_length=2000)
