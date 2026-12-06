"""Etkinlikler, kayıtlar ve yoklamalar için veritabanı işlemleri."""

from sqlalchemy.orm import Session

from app.models import Base, Event


class EventRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get(self, event_id: int) -> Event | None:
        return self.db.get(Event, event_id)

    def add(self, obj: Base) -> None:
        """Yeni bir kaydı (etkinlik, etkinlik kaydı ya da yoklama) veritabanına yazar."""
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)

    def delete(self, obj: Base) -> None:
        self.db.delete(obj)
        self.db.commit()

    def save(self) -> None:
        """Değiştirilmiş kayıtları veritabanına yazar."""
        self.db.commit()

    # Görevlerde buraya eklenecek sorgular:
    #   KB5  list_upcoming(now, limit, offset) → yaklaşan etkinlikler
    #   KB8  get_registration(event_id, user_id) → bir üyenin kaydı ya da None
    #   KB11 get_attendance(event_id, user_id) → bir üyenin yoklaması ya da None
