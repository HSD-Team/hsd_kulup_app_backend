"""Vitrin uç noktaları: projeler ve birimler."""

from fastapi import APIRouter

from app.api.deps import CurrentUserDep, ShowcaseServiceDep
from app.schemas.showcase import ProjectRead, UnitRead

router = APIRouter(tags=["showcase"])


@router.get("/projects", response_model=list[ProjectRead])
def list_projects(user: CurrentUserDep, service: ShowcaseServiceDep) -> list[ProjectRead]:
    """Kulübün projeleri. Hazır: gerçek veritabanından gelir."""
    return service.list_projects()


@router.get("/units", response_model=list[UnitRead])
def list_units(user: CurrentUserDep, service: ShowcaseServiceDep) -> list[UnitRead]:
    """Birimler ve ekip üyeleri. KB3 görevine kadar sahte veri döner."""
    return service.list_units()
