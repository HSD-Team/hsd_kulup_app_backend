import pytest


def test_update_me_rejects_short_name(client, member_headers):
    response = client.patch("/users/me", json={"full_name": "A"}, headers=member_headers)

    assert response.status_code == 422


def test_member_cannot_change_roles(client, member_headers, admin_user):
    response = client.patch(
        f"/users/{admin_user.id}/role", json={"role": "member"}, headers=member_headers
    )

    assert response.status_code == 403


@pytest.mark.skip(reason="KB2 görevi")
def test_update_me_saves_new_name(client, member_headers):
    response = client.patch(
        "/users/me", json={"full_name": "  Ayşe Yılmaz  "}, headers=member_headers
    )

    assert response.status_code == 200
    assert response.json()["full_name"] == "Ayşe Yılmaz"
    assert client.get("/users/me", headers=member_headers).json()["full_name"] == "Ayşe Yılmaz"


@pytest.mark.skip(reason="KB4 görevi (⭐ ekstra)")
def test_admin_makes_member_admin(client, admin_headers, member_user, member_headers):
    response = client.patch(
        f"/users/{member_user.id}/role", json={"role": "admin"}, headers=admin_headers
    )

    assert response.status_code == 200
    assert response.json()["role"] == "admin"
    assert client.get("/users/me", headers=member_headers).json()["role"] == "admin"


@pytest.mark.skip(reason="KB4 görevi (⭐ ekstra)")
def test_change_role_of_missing_user_returns_404(client, admin_headers):
    response = client.patch("/users/999/role", json={"role": "admin"}, headers=admin_headers)

    assert response.status_code == 404
    assert response.json() == {"detail": "Kullanıcı bulunamadı"}
