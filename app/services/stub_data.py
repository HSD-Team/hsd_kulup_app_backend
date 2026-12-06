"""Sprint 0 stub'ları: şema gerçek, veri sahte.

Mobil ekip ilk günden gerçek adrese bağlanabilsin diye henüz yazılmamış uç noktalar
buradaki sahte veriyi döndürür. Sahte kayıtların başlığında ya da adında "(sahte)" yazar.
Oluşturulmuş gibi dönen kayıtların id'si 0'dır ve hiçbir şey veritabanına yazılmaz.

Bir görevi bitirince o uç nokta bu dosyayı kullanmayı bırakır. Hepsi bitince dosyayı
silin (KB16).
"""

from datetime import UTC, datetime, timedelta

from app.models import User
from app.schemas.announcement import AnnouncementCreate, AnnouncementRead
from app.schemas.event import (
    AttendanceCodeRead,
    AttendanceRead,
    EventCreate,
    EventRead,
    EventUpdate,
    RegistrationRead,
)
from app.schemas.showcase import UnitMemberRead, UnitRead
from app.schemas.user import UserCreate, UserRead, UserUpdate


def _now() -> datetime:
    return datetime.now(UTC).replace(microsecond=0)


def _in_days(days: int, hour: int = 15) -> datetime:
    return (_now() + timedelta(days=days)).replace(hour=hour, minute=0, second=0)


# ---------------------------------------------------------------- Kullanıcılar


def registered_user(data: UserCreate) -> UserRead:
    return UserRead(id=0, email=data.email, full_name=data.full_name, role="member")


def updated_user(user: User, data: UserUpdate) -> UserRead:
    full_name = data.full_name if data.full_name is not None else user.full_name
    return UserRead(id=user.id, email=user.email, full_name=full_name, role=user.role)


def user_with_role(user_id: int, role: str) -> UserRead:
    return UserRead(id=user_id, email="uye@hsd.dev", full_name="Deneme Üye (sahte)", role=role)


# ---------------------------------------------------------------- Vitrin


def units() -> list[UnitRead]:
    return [
        UnitRead(
            id=1,
            name="Mobil (sahte)",
            description="Flutter ile kulübün uygulamasını yazan birim.",
            members=[
                UnitMemberRead(id=1, full_name="Elif Kaya", title="Birim lideri"),
                UnitMemberRead(id=2, full_name="Can Demir", title="Üye"),
            ],
        ),
        UnitRead(
            id=2,
            name="Backend (sahte)",
            description="FastAPI ile kulübün API'sini yazan birim.",
            members=[UnitMemberRead(id=3, full_name="Zeynep Arslan", title="Birim lideri")],
        ),
    ]


# ---------------------------------------------------------------- Etkinlikler


def events() -> list[EventRead]:
    return [
        EventRead(
            id=1,
            title="Flutter Atölyesi (sahte)",
            description="Sıfırdan ilk Flutter uygulaması. Bilgisayarınızı getirin.",
            location="B Blok 201",
            starts_at=_in_days(3),
            capacity=30,
            registered_count=12,
        ),
        EventRead(
            id=2,
            title="FastAPI ile İlk API (sahte)",
            description="Router, service ve repository katmanlarıyla küçük bir API.",
            location="Kütüphane Seminer Salonu",
            starts_at=_in_days(10),
            capacity=25,
            registered_count=25,
        ),
        EventRead(
            id=3,
            title="Kulüp Tanışma Buluşması (sahte)",
            description="Birimler kendini tanıtıyor; çay ve simit bizden.",
            location="Kampüs Kafesi",
            starts_at=_in_days(17),
            capacity=80,
            registered_count=41,
        ),
    ]


def event(event_id: int) -> EventRead:
    found = next((e for e in events() if e.id == event_id), None)
    return found if found is not None else events()[0].model_copy(update={"id": event_id})


def created_event(data: EventCreate) -> EventRead:
    return EventRead(id=0, registered_count=0, **data.model_dump())


def updated_event(event_id: int, data: EventUpdate) -> EventRead:
    return event(event_id).model_copy(update=data.model_dump(exclude_unset=True))


def registration(event_id: int, user_id: int) -> RegistrationRead:
    return RegistrationRead(event_id=event_id, user_id=user_id, created_at=_now())


def attendance_code() -> AttendanceCodeRead:
    return AttendanceCodeRead(code="SAHTE-QR-KODU", expires_at=_now() + timedelta(minutes=5))


def attendance(event_id: int, user_id: int) -> AttendanceRead:
    return AttendanceRead(event_id=event_id, user_id=user_id, created_at=_now())


# ---------------------------------------------------------------- Duyurular


def announcements() -> list[AnnouncementRead]:
    return [
        AnnouncementRead(
            id=2,
            title="Flutter Atölyesi kayıtları açıldı (sahte)",
            body="Kontenjan 30 kişi. Etkinlikler sekmesinden kayıt olabilirsiniz.",
            created_at=_now() - timedelta(hours=3),
        ),
        AnnouncementRead(
            id=1,
            title="Kulüp uygulamasına hoş geldiniz (sahte)",
            body="Etkinlikleri, duyuruları ve projeleri artık buradan takip edebilirsiniz.",
            created_at=_now() - timedelta(days=2),
        ),
    ]


def created_announcement(data: AnnouncementCreate) -> AnnouncementRead:
    return AnnouncementRead(id=0, title=data.title, body=data.body, created_at=_now())
