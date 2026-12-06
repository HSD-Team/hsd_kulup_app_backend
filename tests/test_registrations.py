import pytest
from sqlalchemy import select

from app.models import Registration


def register(client, event_id, headers):
    return client.post(f"/events/{event_id}/registrations", headers=headers)


@pytest.mark.skip(reason="KB8 görevi")
def test_member_registers_for_event(client, db_session, member_headers, member_user, make_event):
    event = make_event()

    response = register(client, event.id, member_headers)

    assert response.status_code == 201
    assert response.json()["user_id"] == member_user.id
    saved = db_session.scalar(select(Registration))
    assert (saved.event_id, saved.user_id) == (event.id, member_user.id)


@pytest.mark.skip(reason="KB8 görevi")
def test_register_twice_returns_409(
    client, member_headers, member_user, make_event, add_registration
):
    event = make_event()
    add_registration(event, member_user)

    response = register(client, event.id, member_headers)

    assert response.status_code == 409
    assert response.json() == {"detail": "Bu etkinliğe zaten kayıtlısınız"}


@pytest.mark.skip(reason="KB8 görevi")
def test_register_full_event_returns_409(
    client, member_headers, admin_user, make_event, add_registration
):
    event = make_event(capacity=1)
    add_registration(event, admin_user)

    response = register(client, event.id, member_headers)

    assert response.status_code == 409
    assert response.json() == {"detail": "Kontenjan dolu"}


@pytest.mark.skip(reason="KB8 görevi")
def test_register_started_event_returns_400(client, member_headers, make_event):
    event = make_event(days=-1)

    response = register(client, event.id, member_headers)

    assert response.status_code == 400
    assert response.json() == {"detail": "Etkinlik başladı; kayıt işlemi yapılamaz"}


@pytest.mark.skip(reason="KB8 görevi")
def test_register_missing_event_returns_404(client, member_headers):
    response = register(client, 999, member_headers)

    assert response.status_code == 404


@pytest.mark.skip(reason="KB9 görevi")
def test_member_cancels_registration(
    client, db_session, member_headers, member_user, make_event, add_registration
):
    event = make_event()
    add_registration(event, member_user)

    response = client.delete(f"/events/{event.id}/registrations/me", headers=member_headers)

    assert response.status_code == 204
    assert db_session.scalar(select(Registration)) is None


@pytest.mark.skip(reason="KB9 görevi")
def test_cancel_without_registration_returns_404(client, member_headers, make_event):
    event = make_event()

    response = client.delete(f"/events/{event.id}/registrations/me", headers=member_headers)

    assert response.status_code == 404
    assert response.json() == {"detail": "Bu etkinliğe kaydınız yok"}
