from datetime import UTC, datetime, timedelta

import jwt
import pytest
from sqlalchemy import select

from app.core.config import settings
from app.models import Attendance


def qr_code(event_id, minutes=5, purpose="attendance"):
    """Testte QR kodu, KB10'u beklemeden doğrudan üretilir."""
    payload = {
        "event_id": event_id,
        "purpose": purpose,
        "exp": datetime.now(UTC) + timedelta(minutes=minutes),
    }
    return jwt.encode(payload, settings.secret_key, algorithm="HS256")


def check_in(client, event_id, code, headers):
    return client.post(f"/events/{event_id}/attendance", json={"code": code}, headers=headers)


def test_member_cannot_get_attendance_code(client, member_headers, make_event):
    event = make_event()

    response = client.post(f"/events/{event.id}/attendance-code", headers=member_headers)

    assert response.status_code == 403


@pytest.mark.skip(reason="KB10 görevi")
def test_admin_gets_short_lived_attendance_code(client, admin_headers, make_event):
    event = make_event()

    response = client.post(f"/events/{event.id}/attendance-code", headers=admin_headers)

    assert response.status_code == 200
    body = response.json()
    payload = jwt.decode(body["code"], settings.secret_key, algorithms=["HS256"])
    assert payload["event_id"] == event.id
    assert payload["purpose"] == "attendance"
    expires_at = datetime.fromisoformat(body["expires_at"])
    assert timedelta(minutes=4) < expires_at - datetime.now(UTC) <= timedelta(minutes=5)


@pytest.mark.skip(reason="KB10 görevi")
def test_attendance_code_for_missing_event_returns_404(client, admin_headers):
    response = client.post("/events/999/attendance-code", headers=admin_headers)

    assert response.status_code == 404


@pytest.mark.skip(reason="KB11 görevi")
def test_registered_member_checks_in(
    client, db_session, member_headers, member_user, make_event, add_registration
):
    event = make_event()
    add_registration(event, member_user)

    response = check_in(client, event.id, qr_code(event.id), member_headers)

    assert response.status_code == 201
    saved = db_session.scalar(select(Attendance))
    assert (saved.event_id, saved.user_id) == (event.id, member_user.id)


@pytest.mark.skip(reason="KB11 görevi")
def test_check_in_twice_returns_409(
    client, member_headers, member_user, make_event, add_registration
):
    event = make_event()
    add_registration(event, member_user)
    check_in(client, event.id, qr_code(event.id), member_headers)

    response = check_in(client, event.id, qr_code(event.id), member_headers)

    assert response.status_code == 409
    assert response.json() == {"detail": "Yoklamanız zaten alındı"}


@pytest.mark.skip(reason="KB11 görevi")
def test_expired_code_returns_400(
    client, member_headers, member_user, make_event, add_registration
):
    event = make_event()
    add_registration(event, member_user)

    response = check_in(client, event.id, qr_code(event.id, minutes=-1), member_headers)

    assert response.status_code == 400
    assert response.json() == {"detail": "QR kodunun süresi doldu"}


@pytest.mark.skip(reason="KB11 görevi")
def test_code_of_another_event_returns_400(
    client, member_headers, member_user, make_event, add_registration
):
    event = make_event("Bu etkinlik")
    other = make_event("Başka etkinlik")
    add_registration(event, member_user)

    response = check_in(client, event.id, qr_code(other.id), member_headers)

    assert response.status_code == 400
    assert response.json() == {"detail": "QR kodu geçersiz"}


@pytest.mark.skip(reason="KB11 görevi")
def test_login_token_is_not_an_attendance_code(
    client, member_headers, member_user, make_event, add_registration
):
    event = make_event()
    add_registration(event, member_user)
    login_token = member_headers["Authorization"].removeprefix("Bearer ")

    response = check_in(client, event.id, login_token, member_headers)

    assert response.status_code == 400
    assert response.json() == {"detail": "QR kodu geçersiz"}


@pytest.mark.skip(reason="KB11 görevi")
def test_check_in_without_registration_returns_404(client, member_headers, make_event):
    event = make_event()

    response = check_in(client, event.id, qr_code(event.id), member_headers)

    assert response.status_code == 404
    assert response.json() == {"detail": "Bu etkinliğe kaydınız yok"}
