import pytest

from app.models import Project, Unit, UnitMember


def add_unit(db, name, members=()):
    unit = Unit(name=name, description=f"{name} birimi")
    unit.members = [UnitMember(full_name=n, title=t) for n, t in members]
    db.add(unit)
    db.commit()
    return unit


def test_projects_are_listed_with_unit_name(client, db_session, member_headers):
    mobile = add_unit(db_session, "Mobil")
    db_session.add(Project(name="Kulüp Uygulaması", summary="Flutter", unit=mobile))
    db_session.add(Project(name="API", summary="FastAPI", repo_url="https://example.com"))
    db_session.commit()

    response = client.get("/projects", headers=member_headers)

    assert response.status_code == 200
    assert [(p["name"], p["unit_name"]) for p in response.json()] == [
        ("API", None),
        ("Kulüp Uygulaması", "Mobil"),
    ]


def test_projects_require_login(client):
    assert client.get("/projects").status_code == 401


@pytest.mark.skip(reason="KB3 görevi")
def test_units_are_listed_with_members(client, db_session, member_headers):
    add_unit(db_session, "Mobil", [("Elif Kaya", "Birim lideri"), ("Can Demir", "Üye")])

    response = client.get("/units", headers=member_headers)

    assert response.status_code == 200
    [unit] = response.json()
    assert unit["name"] == "Mobil"
    assert [(m["full_name"], m["title"]) for m in unit["members"]] == [
        ("Elif Kaya", "Birim lideri"),
        ("Can Demir", "Üye"),
    ]


@pytest.mark.skip(reason="KB3 görevi")
def test_units_are_sorted_by_name(client, db_session, member_headers):
    for name in ["Tasarım", "Backend", "Mobil"]:
        add_unit(db_session, name)

    response = client.get("/units", headers=member_headers)

    assert [u["name"] for u in response.json()] == ["Backend", "Mobil", "Tasarım"]
