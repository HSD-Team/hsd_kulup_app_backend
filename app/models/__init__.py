"""Veritabanı tabloları (SQLAlchemy modelleri).

Alembic'in bütün tabloları görebilmesi için her model burada import edilir.
Yeni bir model eklerseniz buraya da ekleyin.
"""

from app.models.announcement import Announcement
from app.models.base import Base
from app.models.event import Attendance, Event, Registration
from app.models.showcase import Project, Unit, UnitMember
from app.models.user import User

__all__ = [
    "Announcement",
    "Attendance",
    "Base",
    "Event",
    "Project",
    "Registration",
    "Unit",
    "UnitMember",
    "User",
]
