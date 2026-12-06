"""Vitrin (projeler ve birimler) için veritabanı işlemleri."""

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models import Project


class ShowcaseRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def list_projects(self) -> list[Project]:
        """Bütün projeler, ada göre sıralı.

        selectinload: her projenin birimini tek bir ek sorguyla birlikte getirir. Yoksa
        her proje için ayrı bir sorgu atılırdı (N+1 sorunu).
        """
        query = select(Project).options(selectinload(Project.unit)).order_by(Project.name)
        return list(self.db.scalars(query))

    # KB3 görevi: list_units buraya gelecek. Adımlar services/showcase_service.py'de.
