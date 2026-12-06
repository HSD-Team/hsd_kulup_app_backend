"""Bütün testlerin ortak hazırlıkları (fixture'lar) bu dosyadadır.

- db_session: her test bellekte boş bir veritabanıyla başlar.
- client: uygulamaya istek atan test istemcisi (veritabanı olarak db_session'ı kullanır).
- admin_user / member_user: hazır kullanıcılar (şifre: 123456).
- admin_headers / member_headers: o kullanıcıyla giriş yapılmış Authorization başlığı.
- make_event: veritabanına etkinlik ekler. make_event(days=-1) dünkü etkinliktir.
- add_registration: bir kullanıcıyı API'yi kullanmadan bir etkinliğe kaydeder.
"""

import os

# Testler .env dosyasına ihtiyaç duymasın diye gizli anahtarı burada veriyoruz.
# app paketi ayarları import anında okur; bu yüzden bu satır import'lardan önce gelir.
os.environ.setdefault("SECRET_KEY", "pytest-icin-gizli-anahtar-en-az-32-bayt!!")

from collections.abc import Callable, Iterator  # noqa: E402
from datetime import UTC, datetime, timedelta  # noqa: E402

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import create_engine  # noqa: E402
from sqlalchemy.orm import Session, sessionmaker  # noqa: E402
from sqlalchemy.pool import StaticPool  # noqa: E402

from app.core.security import hash_password  # noqa: E402
from app.db.session import get_db  # noqa: E402
from app.main import app  # noqa: E402
from app.models import Base, Event, Registration, User  # noqa: E402

PASSWORD = "123456"

# "sqlite://" bellekte çalışan bir veritabanıdır. StaticPool sayesinde testteki
# bütün bağlantılar aynı bellek veritabanını görür.
engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
# Bir testteki bütün istekler aynı oturumu paylaşır. expire_on_commit=True ile her
# kayıttan sonra nesneler veritabanından yeniden okunur; böylece önceki istekten kalan
# eski bir değer (ör. kayıtlı kişi sayısı) testi yanıltmaz.
TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=True)


@pytest.fixture
def db_session() -> Iterator[Session]:
    Base.metadata.create_all(engine)
    with TestingSessionLocal() as session:
        yield session
    Base.metadata.drop_all(engine)


@pytest.fixture
def client(db_session: Session) -> Iterator[TestClient]:
    # Uygulama gerçek veritabanı yerine testin veritabanını kullansın.
    app.dependency_overrides[get_db] = lambda: db_session
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


def _add_user(db: Session, email: str, full_name: str, role: str) -> User:
    user = User(
        email=email, hashed_password=hash_password(PASSWORD), full_name=full_name, role=role
    )
    db.add(user)
    db.commit()
    return user


def _login_headers(client: TestClient, email: str) -> dict[str, str]:
    response = client.post("/auth/login", data={"username": email, "password": PASSWORD})
    return {"Authorization": f"Bearer {response.json()['access_token']}"}


@pytest.fixture
def admin_user(db_session: Session) -> User:
    return _add_user(db_session, "admin@hsd.dev", "Kulüp Yöneticisi", "admin")


@pytest.fixture
def member_user(db_session: Session) -> User:
    return _add_user(db_session, "uye@hsd.dev", "Deneme Üye", "member")


@pytest.fixture
def admin_headers(client: TestClient, admin_user: User) -> dict[str, str]:
    return _login_headers(client, admin_user.email)


@pytest.fixture
def member_headers(client: TestClient, member_user: User) -> dict[str, str]:
    return _login_headers(client, member_user.email)


@pytest.fixture
def make_event(db_session: Session) -> Callable[..., Event]:
    def _make(title: str = "Flutter Atölyesi", days: float = 3, capacity: int = 30) -> Event:
        event = Event(
            title=title,
            description="Deneme etkinliği",
            location="B Blok 201",
            starts_at=datetime.now(UTC) + timedelta(days=days),
            capacity=capacity,
        )
        db_session.add(event)
        db_session.commit()
        return event

    return _make


@pytest.fixture
def add_registration(db_session: Session) -> Callable[[Event, User], Registration]:
    def _add(event: Event, user: User) -> Registration:
        registration = Registration(event_id=event.id, user_id=user.id)
        db_session.add(registration)
        db_session.commit()
        return registration

    return _add
