from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy import select

from app.models import Event, Registration


def future(days=7):
    return (datetime.now(UTC) + timedelta(days=days)).isoformat()


def event_json(**changes):
    data = {
        "title": "Flutter Atölyesi",
        "description": "İlk uygulama",
        "location": "B Blok 201",
        "starts_at": future(),
        "capacity": 30,
    }
    return data | changes


def test_member_cannot_create_event(client, member_headers):
    response = client.post("/events", json=event_json(), headers=member_headers)

    assert response.status_code == 403


def test_event_date_must_have_timezone(client, admin_headers):
    response = client.post(
        "/events", json=event_json(starts_at="2030-01-01T18:00:00"), headers=admin_headers
    )

    assert response.status_code == 422


@pytest.mark.skip(reason="KB5 görevi")
def test_list_events_shows_only_upcoming_soonest_first(client, member_headers, make_event):
    make_event("C", days=10)
    make_event("A", days=1)
    make_event("Geçmiş", days=-2)
    make_event("B", days=5)

    response = client.get("/events", headers=member_headers)

    assert response.status_code == 200
    assert [e["title"] for e in response.json()] == ["A", "B", "C"]


@pytest.mark.skip(reason="KB5 görevi")
def test_list_events_paginates(client, member_headers, make_event):
    for days, title in enumerate(["A", "B", "C"], start=1):
        make_event(title, days=days)

    response = client.get("/events?limit=2&offset=1", headers=member_headers)

    assert [e["title"] for e in response.json()] == ["B", "C"]


@pytest.mark.skip(reason="KB5 görevi")
def test_list_events_shows_registration_info(
    client, member_headers, member_user, admin_user, make_event, add_registration
):
    event = make_event(capacity=10)
    add_registration(event, member_user)
    add_registration(event, admin_user)

    [item] = client.get("/events", headers=member_headers).json()

    assert item["registered_count"] == 2
    assert item["is_registered"] is True


@pytest.mark.skip(reason="KB6 görevi")
def test_get_event_returns_detail(client, member_headers, make_event):
    event = make_event("Git Atölyesi", capacity=12)

    response = client.get(f"/events/{event.id}", headers=member_headers)

    assert response.status_code == 200
    body = response.json()
    assert body["title"] == "Git Atölyesi"
    assert body["capacity"] == 12
    assert body["is_registered"] is False


@pytest.mark.skip(reason="KB6 görevi")
def test_get_missing_event_returns_404(client, member_headers):
    response = client.get("/events/999", headers=member_headers)

    assert response.status_code == 404
    assert response.json() == {"detail": "Etkinlik bulunamadı"}


@pytest.mark.skip(reason="KB7 görevi")
def test_admin_creates_event(client, db_session, admin_headers):
    response = client.post("/events", json=event_json(), headers=admin_headers)

    assert response.status_code == 201
    assert response.json()["id"] > 0
    saved = db_session.scalar(select(Event))
    assert saved is not None
    assert saved.title == "Flutter Atölyesi"


@pytest.mark.skip(reason="KB7 görevi")
def test_create_event_in_past_returns_400(client, admin_headers):
    response = client.post("/events", json=event_json(starts_at=future(-1)), headers=admin_headers)

    assert response.status_code == 400
    assert response.json() == {"detail": "Etkinlik tarihi geçmişte olamaz"}


@pytest.mark.skip(reason="KB15 görevi")
def test_admin_updates_only_sent_fields(client, db_session, admin_headers, make_event):
    event = make_event("Eski Başlık", capacity=30)

    response = client.patch(f"/events/{event.id}", json={"capacity": 40}, headers=admin_headers)

    assert response.status_code == 200
    saved = db_session.get(Event, event.id)
    assert saved.capacity == 40
    assert saved.title == "Eski Başlık"


@pytest.mark.skip(reason="KB15 görevi")
def test_capacity_cannot_drop_below_registrations(
    client, admin_headers, admin_user, member_user, make_event, add_registration
):
    event = make_event(capacity=5)
    add_registration(event, admin_user)
    add_registration(event, member_user)

    response = client.patch(f"/events/{event.id}", json={"capacity": 1}, headers=admin_headers)

    assert response.status_code == 409
    assert response.json() == {"detail": "Kontenjan kayıtlı kişi sayısından az olamaz"}


@pytest.mark.skip(reason="KB15 görevi")
def test_admin_deletes_event_with_registrations(
    client, db_session, admin_headers, member_user, make_event, add_registration
):
    event = make_event()
    add_registration(event, member_user)

    response = client.delete(f"/events/{event.id}", headers=admin_headers)

    assert response.status_code == 204
    assert db_session.scalar(select(Event)) is None
    assert db_session.scalar(select(Registration)) is None


@pytest.mark.skip(reason="KB15 görevi")
def test_delete_missing_event_returns_404(client, admin_headers):
    response = client.delete("/events/999", headers=admin_headers)

    assert response.status_code == 404
