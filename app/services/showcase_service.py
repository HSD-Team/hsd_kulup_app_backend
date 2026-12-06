"""Vitrin: projeler ve birimler.

list_projects hazır bir örnek: router → service → repository → veritabanı.
KB3'ü yazarken onu örnek alın.
"""

from app.repositories.showcase_repository import ShowcaseRepository
from app.schemas.showcase import ProjectRead, UnitRead
from app.services import stub_data


class ShowcaseService:
    def __init__(self, repo: ShowcaseRepository) -> None:
        self.repo = repo

    def list_projects(self) -> list[ProjectRead]:
        return [ProjectRead.model_validate(project) for project in self.repo.list_projects()]

    def list_units(self) -> list[UnitRead]:
        # TODO(KB3) · Sprint 1 · Orta: GET /units — birimler ve ekip üyeleri
        # Ne yapacaksınız: Birimleri, her birinin ekip üyeleriyle birlikte veritabanından
        #   getirin. Şu an sahte veri dönüyor.
        # Adımlar:
        #   1) repositories/showcase_repository.py'ye list_units ekleyin:
        #        query = select(Unit).options(selectinload(Unit.members)).order_by(Unit.name)
        #        return list(self.db.scalars(query))
        #      (Unit'i app.models'ten import edin. selectinload için list_projects'e bakın.)
        #   2) Burada: return [UnitRead.model_validate(unit) for unit in self.repo.list_units()]
        #   3) Alttaki stub satırını silin.
        # Bitti mi?: tests/test_showcase.py → KB3 testleri skip'siz geçer.
        return stub_data.units()
