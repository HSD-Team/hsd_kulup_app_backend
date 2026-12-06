"""Bütün modellerin ortak parçaları."""

from datetime import UTC, datetime

from sqlalchemy import DateTime, MetaData
from sqlalchemy.engine import Dialect
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.types import TypeDecorator

# Kısıtlara otomatik ad verir (ör. uq_questions_word). SQLite'ta Alembic tabloyu
# kopyalayarak değiştirir ve adı olmayan bir kısıtı ekleyip silemez.
# B4 ⭐ (unique kısıt) ve B9 (yabancı anahtar) migration'ları bu adlara dayanır.
NAMING_CONVENTION = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}


class Base(DeclarativeBase):
    """Bütün tablolar bu sınıftan türer. Alembic tabloları Base.metadata'dan okur."""

    metadata = MetaData(naming_convention=NAMING_CONVENTION)


def utc_now() -> datetime:
    return datetime.now(UTC)


class UTCDateTime(TypeDecorator[datetime]):
    """Saati her zaman UTC olarak geri veren tarih sütunu.

    SQLite saat dilimini saklamaz; okurken tarihi yeniden UTC olarak işaretleriz.
    Böylece API her veritabanında "2026-12-03T10:00:00Z" biçiminde tarih döndürür.
    """

    impl = DateTime(timezone=True)
    cache_ok = True

    def process_result_value(self, value: datetime | None, dialect: Dialect) -> datetime | None:
        if value is None:
            return None
        if value.tzinfo is None:
            return value.replace(tzinfo=UTC)
        return value.astimezone(UTC)
