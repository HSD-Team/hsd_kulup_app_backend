from datetime import UTC, datetime, timedelta

import jwt
import pytest

from app.core.config import settings


def login(client, email, password="123456"):
    # Giriş isteği JSON değil, form olarak gönderilir (username + password).
    return client.post("/auth/login", data={"username": email, "password": password})


def test_login_returns_token(client, admin_user):
    response = login(client, "admin@hsd.dev")

    assert response.status_code == 200
    body = response.json()
    assert body["token_type"] == "bearer"
    assert body["access_token"]


def test_login_wrong_password_returns_401(client, admin_user):
    response = login(client, "admin@hsd.dev", "yanlis-sifre")

    assert response.status_code == 401
    assert response.json() == {"detail": "E-posta veya şifre hatalı"}


def test_me_without_token_returns_401(client):
    response = client.get("/users/me")

    assert response.status_code == 401
    assert response.json() == {"detail": "Giriş yapmanız gerekiyor"}


def test_me_with_broken_token_returns_401(client):
    response = client.get("/users/me", headers={"Authorization": "Bearer bozuk-token"})

    assert response.status_code == 401


def test_me_with_expired_token_says_session_expired(client, member_user):
    token = jwt.encode(
        {"sub": str(member_user.id), "exp": datetime.now(UTC) - timedelta(minutes=1)},
        settings.secret_key,
        algorithm="HS256",
    )

    response = client.get("/users/me", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 401
    assert response.json() == {"detail": "Oturum süresi doldu"}


def test_me_returns_current_user(client, admin_headers):
    response = client.get("/users/me", headers=admin_headers)

    assert response.status_code == 200
    body = response.json()
    assert body["email"] == "admin@hsd.dev"
    assert body["full_name"] == "Kulüp Yöneticisi"
    assert body["role"] == "admin"


@pytest.mark.skip(reason="KB1 görevi")
def test_register_creates_member_who_can_login(client):
    response = client.post(
        "/auth/register",
        json={"full_name": "Yeni Üye", "email": "Yeni@hsd.dev", "password": "123456"},
    )

    assert response.status_code == 201
    body = response.json()
    assert body["id"] > 0
    assert body["email"] == "yeni@hsd.dev"
    assert body["role"] == "member"
    assert login(client, "yeni@hsd.dev").status_code == 200


@pytest.mark.skip(reason="KB1 görevi")
def test_register_duplicate_email_returns_409(client, member_user):
    response = client.post(
        "/auth/register",
        json={"full_name": "Başka Biri", "email": "uye@hsd.dev", "password": "123456"},
    )

    assert response.status_code == 409
    assert response.json() == {"detail": "Bu e-posta zaten kayıtlı"}
