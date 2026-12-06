"""Duyuru uç noktaları."""

from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Query

from app.api.deps import AdminDep, AnnouncementServiceDep, CurrentUserDep
from app.schemas.announcement import AnnouncementCreate, AnnouncementRead
from app.services.notification_service import notify_new_announcement

router = APIRouter(prefix="/announcements", tags=["announcements"])


@router.get("", response_model=list[AnnouncementRead])
def list_announcements(
    user: CurrentUserDep,
    service: AnnouncementServiceDep,
    limit: Annotated[int, Query(ge=1, le=50)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> list[AnnouncementRead]:
    """Duyurular, en yenisi önce. KB12'ye kadar sahte veri."""
    return service.list_latest(limit, offset)


@router.post("", response_model=AnnouncementRead, status_code=201)
def create_announcement(
    data: AnnouncementCreate,
    admin: AdminDep,
    service: AnnouncementServiceDep,
    background_tasks: BackgroundTasks,
) -> AnnouncementRead:
    """Yönetici duyuru yayınlar; cevap gittikten sonra bildirim gönderilir.

    KB13'e kadar sahte veri döner (kaydedilmez).
    """
    announcement = service.create(data, admin)
    background_tasks.add_task(
        notify_new_announcement, announcement.id, announcement.title, announcement.body
    )
    return announcement
