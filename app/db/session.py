"""Veritabanı bağlantısı ve her istek için oturum (Session) üretimi."""

from collections.abc import Iterator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import settings

# SQLite bir bağlantıyı tek thread'e bağlar. FastAPI istekleri farklı thread'lerde
# çalıştığı için SQLite'ta bu kontrolü kapatıyoruz. PostgreSQL'de gerek yok.
_connect_args = {"check_same_thread": False} if settings.database_url.startswith("sqlite") else {}

engine = create_engine(settings.database_url, connect_args=_connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


def get_db() -> Iterator[Session]:
    """Her istek için bir oturum açar; istek bitince oturumu kapatır."""
    with SessionLocal() as db:
        yield db
