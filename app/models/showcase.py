"""Vitrin: kulübün birimleri, birim ekipleri ve projeleri."""

from datetime import datetime

from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, UTCDateTime, utc_now


class Unit(Base):
    """Kulübün bir birimi: Mobil, Backend, Tasarım…"""

    __tablename__ = "units"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80), unique=True)
    description: Mapped[str] = mapped_column(Text, default="")

    members: Mapped[list["UnitMember"]] = relationship(
        back_populates="unit", cascade="all, delete-orphan", order_by="UnitMember.id"
    )


class UnitMember(Base):
    """Bir birimin ekibindeki kişi. Uygulama kullanıcısı olması gerekmez."""

    __tablename__ = "unit_members"

    id: Mapped[int] = mapped_column(primary_key=True)
    unit_id: Mapped[int] = mapped_column(ForeignKey("units.id", ondelete="CASCADE"), index=True)
    full_name: Mapped[str] = mapped_column(String(100))
    # Ekipteki görevi: "Birim lideri", "Üye"…
    title: Mapped[str] = mapped_column(String(80))

    unit: Mapped[Unit] = relationship(back_populates="members")


class Project(Base):
    __tablename__ = "projects"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)
    summary: Mapped[str] = mapped_column(Text)
    repo_url: Mapped[str | None] = mapped_column(String(255))
    # Projeyi yürüten birim (olmayabilir).
    unit_id: Mapped[int | None] = mapped_column(ForeignKey("units.id", ondelete="SET NULL"))
    created_at: Mapped[datetime] = mapped_column(UTCDateTime, default=utc_now)

    unit: Mapped[Unit | None] = relationship()

    @property
    def unit_name(self) -> str | None:
        return self.unit.name if self.unit is not None else None
