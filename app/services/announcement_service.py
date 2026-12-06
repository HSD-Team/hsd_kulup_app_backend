"""Duyuru iş kuralları."""

from app.models import User
from app.repositories.announcement_repository import AnnouncementRepository
from app.schemas.announcement import AnnouncementCreate, AnnouncementRead
from app.services import stub_data


class AnnouncementService:
    def __init__(self, announcements: AnnouncementRepository) -> None:
        self.announcements = announcements

    def list_latest(self, limit: int, offset: int) -> list[AnnouncementRead]:
        # TODO(KB12) · Sprint 3 · Kolay: GET /announcements — en yeni duyurular
        # Ne yapacaksınız: Duyuruları en yenisi önce olacak şekilde sayfa sayfa döndürün.
        #   Şu an sahte veri dönüyor.
        # Adımlar:
        #   1) repositories/announcement_repository.py'ye list_latest ekleyin:
        #        select(Announcement)
        #        .order_by(Announcement.created_at.desc(), Announcement.id.desc())
        #        .limit(limit).offset(offset)
        #      (Aynı saniyede eklenen iki duyurunun sırası id ile belli olur.)
        #   2) return [AnnouncementRead.model_validate(a) for a in ...]
        #   3) Alttaki stub satırını silin.
        # Bitti mi?: tests/test_announcements.py → KB12 testleri skip'siz geçer.
        return stub_data.announcements()[offset : offset + limit]

    def create(self, data: AnnouncementCreate, admin: User) -> AnnouncementRead:
        # TODO(KB13) · Sprint 3 · Orta: POST /announcements — yönetici duyuru yayınlar
        # Ne yapacaksınız: Duyuruyu kaydedin. Bildirimi router arka planda gönderir
        #   (api/routers/announcements.py → notify_new_announcement). Şu an sahte veri dönüyor.
        # Adımlar:
        #   1) announcement = Announcement(title=data.title.strip(), body=data.body.strip(),
        #                                  created_by_id=admin.id)
        #      (Announcement'ı app.models'ten import edin.)
        #   2) return AnnouncementRead.model_validate(self.announcements.add(announcement))
        #   3) Alttaki stub satırını silin.
        # Bitti mi?: tests/test_announcements.py → KB13 testleri skip'siz geçer.
        return stub_data.created_announcement(data)
