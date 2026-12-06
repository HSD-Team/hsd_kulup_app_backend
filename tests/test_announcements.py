from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy import select

from app.api.routers import announcements as announcements_router
from app.models import Announcement


def add_announcement(db, title, hours_ago):
    db.add(
        Announcement(
            title=title,
            body=f"{title} metni",
            created_at=datetime.now(UTC) - timedelta(hours=hours_ago),
        )
    )
    db.commit()


def test_member_cannot_publish(client, member_headers):
    response = client.post(
        "/announcements", json={"title": "Deneme", "body": "Metin"}, headers=member_headers
    )

    assert response.status_code == 403


def test_announcement_needs_a_title(client, admin_headers):
    response = client.post(
        "/announcements", json={"title": "", "body": "Metin"}, headers=admin_headers
    )

    assert response.status_code == 422


@pytest.mark.skip(reason="KB12 görevi")
def test_announcements_newest_first(client, db_session, member_headers):
    add_announcement(db_session, "Eski", hours_ago=48)
    add_announcement(db_session, "Yeni", hours_ago=1)
    add_announcement(db_session, "Orta", hours_ago=5)

    response = client.get("/announcements", headers=member_headers)

    assert response.status_code == 200
    assert [a["title"] for a in response.json()] == ["Yeni", "Orta", "Eski"]


@pytest.mark.skip(reason="KB12 görevi")
def test_announcements_paginate(client, db_session, member_headers):
    for hours, title in enumerate(["A", "B", "C"], start=1):
        add_announcement(db_session, title, hours_ago=hours)

    response = client.get("/announcements?limit=1&offset=1", headers=member_headers)

    assert [a["title"] for a in response.json()] == ["B"]


@pytest.mark.skip(reason="KB13 görevi")
def test_admin_publishes_announcement_and_notification_follows(
    client, db_session, admin_headers, monkeypatch
):
    sent = []
    monkeypatch.setattr(
        announcements_router, "notify_new_announcement", lambda *args: sent.append(args)
    )

    response = client.post(
        "/announcements",
        json={"title": "Atölye ertelendi", "body": "Yeni tarih: Cuma 18.00"},
        headers=admin_headers,
    )

    assert response.status_code == 201
    body = response.json()
    assert body["id"] > 0
    assert db_session.scalar(select(Announcement)).title == "Atölye ertelendi"
    assert sent == [(body["id"], "Atölye ertelendi", "Yeni tarih: Cuma 18.00")]
