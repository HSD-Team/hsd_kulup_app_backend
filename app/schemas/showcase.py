"""Vitrin şemaları: projeler ve birimler."""

from pydantic import BaseModel, ConfigDict


class ProjectRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    summary: str
    repo_url: str | None
    # Projeyi yürüten birimin adı (yoksa null).
    unit_name: str | None


class UnitMemberRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    title: str


class UnitRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str
    members: list[UnitMemberRead]
