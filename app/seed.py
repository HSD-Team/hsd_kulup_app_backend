"""Veritabanını ilk kullanıma hazırlar: yönetici, deneme üyesi ve örnek veriler.

Çalıştırmak için (önce: .venv\\Scripts\\alembic upgrade head):
    .venv\\Scripts\\python -m app.seed

Tekrar çalıştırmak güvenlidir: var olan kayıtlar atlanır.
"""

from datetime import UTC, datetime, timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.security import hash_password
from app.db.session import SessionLocal
from app.models import Announcement, Event, Project, Unit, UnitMember, User

UNITS = [
    (
        "Mobil",
        "Flutter ile kulübün uygulamasını yazan birim.",
        [("Elif Kaya", "Birim lideri"), ("Can Demir", "Üye"), ("Deniz Şahin", "Üye")],
    ),
    (
        "Backend",
        "FastAPI ve PostgreSQL ile kulübün API'sini yazan birim.",
        [("Zeynep Arslan", "Birim lideri"), ("Mert Yıldız", "Üye")],
    ),
    (
        "Tasarım",
        "Uygulamanın ekranlarını ve kulübün görsellerini hazırlayan birim.",
        [("Ayşe Koç", "Birim lideri")],
    ),
]

PROJECTS = [
    (
        "Kulüp Uygulaması",
        "Etkinlikler, QR yoklama, duyurular ve vitrin: bu repoların asıl ürünü.",
        "https://github.com/HSD-Team/hsd_kulup_app",
        "Mobil",
    ),
    (
        "Kulüp API'si",
        "Kulüp uygulamasının FastAPI backend'i.",
        "https://github.com/HSD-Team/hsd_kulup_app_backend",
        "Backend",
    ),
    (
        "HSD Tabuu",
        "Eğitimin ilk dönemindeki ekip oyunu: Tabu kelime oyunu ve API'si.",
        "https://github.com/HSD-Team/hsd_tabuu_backend",
        "Backend",
    ),
]

# (başlık, açıklama, yer, kaç gün sonra, kontenjan). Eksi gün: geçmiş etkinlik.
EVENTS = [
    ("Flutter Atölyesi", "Sıfırdan ilk Flutter uygulaması.", "B Blok 201", 3, 30),
    ("FastAPI ile İlk API", "Katmanlı mimariyle küçük bir API.", "Seminer Salonu", 10, 25),
    ("Kulüp Tanışma Buluşması", "Birimler kendini tanıtıyor.", "Kampüs Kafesi", 17, 80),
    ("Git ve GitHub Atölyesi", "Branch, PR ve code review.", "B Blok 105", -7, 40),
]

ANNOUNCEMENTS = [
    ("Kulüp uygulamasına hoş geldiniz", "Etkinlikleri ve duyuruları buradan takip edin."),
    ("Flutter Atölyesi kayıtları açıldı", "Kontenjan 30 kişi. Etkinlikler sekmesinden kayıt olun."),
]


def _add_user(db: Session, email: str, password: str | None, full_name: str, role: str) -> bool:
    email = email.strip().lower()
    if not password or db.scalar(select(User).where(User.email == email)) is not None:
        return False
    db.add(
        User(email=email, hashed_password=hash_password(password), full_name=full_name, role=role)
    )
    return True


def seed(db: Session) -> dict[str, int]:
    """Eklenen kayıt sayılarını döndürür: {"users": 2, "units": 3, ...}."""
    added = {"users": 0, "units": 0, "projects": 0, "events": 0, "announcements": 0}

    admin = settings.first_admin_email, settings.first_admin_password, "Kulüp Yöneticisi"
    member = settings.demo_member_email, settings.demo_member_password, "Deneme Üye"
    added["users"] += _add_user(db, *admin, role="admin")
    added["users"] += _add_user(db, *member, role="member")

    units: dict[str, Unit] = {}
    for name, description, members in UNITS:
        unit = db.scalar(select(Unit).where(Unit.name == name))
        if unit is None:
            unit = Unit(name=name, description=description)
            unit.members = [UnitMember(full_name=n, title=t) for n, t in members]
            db.add(unit)
            added["units"] += 1
        units[name] = unit

    for name, summary, repo_url, unit_name in PROJECTS:
        if db.scalar(select(Project).where(Project.name == name)) is None:
            db.add(Project(name=name, summary=summary, repo_url=repo_url, unit=units[unit_name]))
            added["projects"] += 1

    today = datetime.now(UTC).replace(hour=15, minute=0, second=0, microsecond=0)
    for title, description, location, days, capacity in EVENTS:
        if db.scalar(select(Event).where(Event.title == title)) is None:
            starts_at = today + timedelta(days=days)
            db.add(
                Event(
                    title=title,
                    description=description,
                    location=location,
                    starts_at=starts_at,
                    capacity=capacity,
                )
            )
            added["events"] += 1

    for title, body in ANNOUNCEMENTS:
        if db.scalar(select(Announcement).where(Announcement.title == title)) is None:
            db.add(Announcement(title=title, body=body))
            added["announcements"] += 1

    db.commit()
    return added


def main() -> None:
    with SessionLocal() as db:
        added = seed(db)
    for table, count in added.items():
        print(f"{table}: {count} kayıt eklendi")
    if not settings.first_admin_password:
        print("Yönetici oluşturulmadı: .env içinde FIRST_ADMIN_PASSWORD boş.")


if __name__ == "__main__":
    main()
