"""Duyurular için veritabanı işlemleri."""

from sqlalchemy.orm import Session

from app.models import Announcement


class AnnouncementRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def add(self, announcement: Announcement) -> Announcement:
        self.db.add(announcement)
        self.db.commit()
        self.db.refresh(announcement)
        return announcement

    # KB12 görevi: list_latest(limit, offset) buraya gelecek. Adımlar
    # services/announcement_service.py'de.
