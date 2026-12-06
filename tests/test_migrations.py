from alembic import command
from alembic.autogenerate import compare_metadata
from alembic.config import Config
from alembic.migration import MigrationContext
from sqlalchemy import create_engine, inspect

from app.core.config import settings
from app.models import Base


def _upgraded_db(tmp_path, monkeypatch) -> str:
    """Geçici bir SQLite veritabanını `alembic upgrade head` ile kurar."""
    db_url = f"sqlite:///{(tmp_path / 'migration.db').as_posix()}"
    monkeypatch.setattr(settings, "database_url", db_url)
    command.upgrade(Config("alembic.ini"), "head")
    return db_url


def test_migrations_create_all_tables(tmp_path, monkeypatch):
    db_url = _upgraded_db(tmp_path, monkeypatch)

    engine = create_engine(db_url)
    tables = set(inspect(engine).get_table_names())
    engine.dispose()
    assert {
        "users",
        "events",
        "registrations",
        "attendances",
        "announcements",
        "units",
        "unit_members",
        "projects",
    } <= tables


def test_models_match_migrations(tmp_path, monkeypatch):
    """Modeller değiştiyse migration da yazılmalı.

    Bu test kırmızıysa: `alembic revision --autogenerate -m "ne değişti"` ile yeni bir
    migration üretin, dosyayı okuyun ve commit'leyin.
    """
    db_url = _upgraded_db(tmp_path, monkeypatch)

    engine = create_engine(db_url)
    with engine.connect() as connection:
        diff = compare_metadata(MigrationContext.configure(connection), Base.metadata)
    engine.dispose()
    assert diff == []
