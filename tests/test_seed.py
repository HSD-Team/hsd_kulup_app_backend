from sqlalchemy import func, select

from app.core.config import settings
from app.core.security import verify_password
from app.models import Event, Project, Unit, User
from app.seed import seed


def test_seed_adds_users_and_sample_data(db_session, monkeypatch):
    monkeypatch.setattr(settings, "first_admin_password", "gizli123")
    monkeypatch.setattr(settings, "demo_member_password", "uye123")

    added = seed(db_session)

    assert added["users"] == 2
    admin = db_session.scalar(select(User).where(User.role == "admin"))
    assert verify_password("gizli123", admin.hashed_password)
    assert db_session.scalar(select(func.count()).select_from(Unit)) == added["units"] > 0
    assert db_session.scalar(select(func.count()).select_from(Project)) == added["projects"] > 0
    assert db_session.scalar(select(func.count()).select_from(Event)) == added["events"] > 0


def test_seed_twice_adds_nothing_new(db_session, monkeypatch):
    monkeypatch.setattr(settings, "first_admin_password", "gizli123")
    seed(db_session)

    added = seed(db_session)

    assert set(added.values()) == {0}


def test_seed_without_passwords_creates_no_users(db_session, monkeypatch):
    monkeypatch.setattr(settings, "first_admin_password", None)
    monkeypatch.setattr(settings, "demo_member_password", None)

    added = seed(db_session)

    assert added["users"] == 0
