"""Etkinlik iş kuralları: listeleme, detay, ekleme, değiştirme, silme."""

from app.models import User
from app.repositories.event_repository import EventRepository
from app.schemas.event import EventCreate, EventRead, EventUpdate
from app.services import stub_data


class EventService:
    def __init__(self, events: EventRepository) -> None:
        self.events = events

    def list_upcoming(self, user: User, limit: int, offset: int) -> list[EventRead]:
        # TODO(KB5) · Sprint 2 · Orta: GET /events — yaklaşan etkinlikler
        # Ne yapacaksınız: Henüz başlamamış etkinlikleri en yakın tarihli önce olacak şekilde,
        #   sayfa sayfa (limit / offset) döndürün. Şu an sahte veri dönüyor.
        # Adımlar:
        #   1) repositories/event_repository.py'ye list_upcoming ekleyin:
        #        def list_upcoming(self, now: datetime, limit: int, offset: int) -> list[Event]:
        #            query = (
        #                select(Event)
        #                .where(Event.starts_at >= now)
        #                .order_by(Event.starts_at)
        #                .limit(limit)
        #                .offset(offset)
        #            )
        #            return list(self.db.scalars(query))
        #   2) Burada şimdiki zamanla çağırın: datetime.now(UTC)
        #   3) Her etkinliği cevaba çevirin; kayıtlı sayısı ve is_registered kendiliğinden dolar:
        #        return [EventRead.of(event, user.id) for event in events]
        #   4) Alttaki stub satırını silin.
        # Bitti mi?: tests/test_events.py → KB5 testleri skip'siz geçer.
        return stub_data.events()[offset : offset + limit]

    def get(self, event_id: int, user: User) -> EventRead:
        # TODO(KB6) · Sprint 2 · Kolay: GET /events/{id} — etkinlik detayı
        # Ne yapacaksınız: Etkinliği id'siyle getirin; yoksa 404. Şu an sahte veri dönüyor.
        # Adımlar:
        #   1) event = self.events.get(event_id); None ise EventNotFoundError fırlatın.
        #   2) return EventRead.of(event, user.id)
        #   3) Alttaki stub satırını silin.
        # Bitti mi?: tests/test_events.py → KB6 testleri skip'siz geçer.
        return stub_data.event(event_id)

    def create(self, data: EventCreate, admin: User) -> EventRead:
        # TODO(KB7) · Sprint 2 · Kolay: POST /events — yönetici etkinlik ekler
        # Ne yapacaksınız: Etkinliği kaydedin; tarihi geçmişteyse 400. Şu an sahte veri dönüyor.
        # Adımlar:
        #   1) data.starts_at <= datetime.now(UTC) ise EventInPastError fırlatın.
        #   2) event = Event(**data.model_dump(), created_by_id=admin.id)
        #      (Event'i app.models'ten import edin.)
        #   3) self.events.add(event); return EventRead.of(event, admin.id)
        #   4) Alttaki stub satırını silin.
        # Bitti mi?: tests/test_events.py → KB7 testleri skip'siz geçer.
        return stub_data.created_event(data)

    def update(self, event_id: int, data: EventUpdate) -> EventRead:
        # TODO(KB15) · Sprint 3 · Orta: PATCH /events/{id} — yönetici etkinliği değiştirir
        # Ne yapacaksınız: Yalnızca gönderilen alanları değiştirin. Şu an sahte veri dönüyor.
        # Adımlar:
        #   1) Etkinliği bulun; yoksa EventNotFoundError.
        #   2) changes = data.model_dump(exclude_unset=True)
        #      Yeni tarih geçmişteyse EventInPastError.
        #      Yeni kontenjan kayıtlı kişi sayısından (event.registered_count) azsa
        #      CapacityTooSmallError.
        #   3) for field, value in changes.items(): setattr(event, field, value)
        #   4) self.events.save(); return EventRead.of(event)
        #   5) Alttaki stub satırını silin; sonra aşağıdaki delete'e geçin.
        # Bitti mi?: tests/test_events.py → KB15 testleri skip'siz geçer.
        return stub_data.updated_event(event_id, data)

    def delete(self, event_id: int) -> None:
        # TODO(KB15) · 2. kısım: DELETE /events/{id}
        #   Etkinliği bulun (yoksa EventNotFoundError) ve self.events.delete(event) ile silin.
        #   Kayıtlar ve yoklamalar da silinir (models/event.py → cascade). Alttaki return'ü silin.
        return None
