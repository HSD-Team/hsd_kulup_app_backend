"""Etkinlik, kayıt ve yoklama şemaları."""

from datetime import datetime

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field

from app.models import Event


class EventRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    location: str
    starts_at: datetime
    capacity: int
    registered_count: int = 0
    # Giriş yapan kullanıcı bu etkinliğe kayıtlı mı?
    is_registered: bool = False

    @classmethod
    def of(cls, event: Event, user_id: int | None = None) -> "EventRead":
        """Veritabanındaki etkinlikten cevabı kurar. Hazır.

        is_registered, user_id'si verilen kullanıcıya göre doldurulur.
        """
        data = cls.model_validate(event)
        data.is_registered = user_id is not None and any(
            registration.user_id == user_id for registration in event.registrations
        )
        return data


class EventCreate(BaseModel):
    """POST /events isteği (yönetici)."""

    title: str = Field(min_length=3, max_length=120)
    description: str = Field(default="", max_length=2000)
    location: str = Field(min_length=2, max_length=120)
    # Saat dilimi zorunlu: "2026-11-05T18:00:00Z"
    starts_at: AwareDatetime
    capacity: int = Field(ge=1, le=1000)


class EventUpdate(BaseModel):
    """PATCH /events/{id} isteği (yönetici). Yalnızca gönderilen alanlar değişir."""

    title: str | None = Field(default=None, min_length=3, max_length=120)
    description: str | None = Field(default=None, max_length=2000)
    location: str | None = Field(default=None, min_length=2, max_length=120)
    starts_at: AwareDatetime | None = None
    capacity: int | None = Field(default=None, ge=1, le=1000)


class RegistrationRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    event_id: int
    user_id: int
    created_at: datetime


class AttendanceCodeRead(BaseModel):
    """Yöneticinin ekranda QR olarak göstereceği kod."""

    code: str
    expires_at: datetime


class AttendanceCreate(BaseModel):
    """Üyenin okuttuğu QR kodu."""

    code: str = Field(min_length=1)


class AttendanceRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    event_id: int
    user_id: int
    created_at: datetime
