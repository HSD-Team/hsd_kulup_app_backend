"""Etkinliğe kayıt ve kayıt iptali iş kuralları."""

from app.models import User
from app.repositories.event_repository import EventRepository
from app.schemas.event import RegistrationRead
from app.services import stub_data


class RegistrationService:
    def __init__(self, events: EventRepository) -> None:
        self.events = events

    def register(self, event_id: int, user: User) -> RegistrationRead:
        # TODO(KB8) · Sprint 2 · Orta: POST /events/{id}/registrations — etkinliğe kayıt
        # Ne yapacaksınız: Üyeyi etkinliğe kaydedin. Kurallar sırayla:
        #   etkinlik yoksa 404 · başlamışsa 400 · zaten kayıtlıysa 409 · kontenjan doluysa 409.
        #   Şu an sahte veri dönüyor: hiçbir şey kaydedilmiyor.
        # Adımlar:
        #   1) Etkinliği bulun; yoksa EventNotFoundError.
        #   2) event.starts_at <= datetime.now(UTC) ise EventAlreadyStartedError.
        #   3) repositories/event_repository.py'ye get_registration ekleyin:
        #        select(Registration).where(Registration.event_id == event_id,
        #                                   Registration.user_id == user_id)
        #      Kayıt varsa AlreadyRegisteredError.
        #   4) event.registered_count >= event.capacity ise EventFullError.
        #   5) registration = Registration(event=event, user_id=user.id)
        #      self.events.add(registration)
        #      return RegistrationRead.model_validate(registration)
        #   6) Alttaki stub satırını silin.
        # Bitti mi?: tests/test_registrations.py → KB8 testleri skip'siz geçer.
        return stub_data.registration(event_id, user.id)

    def cancel(self, event_id: int, user: User) -> None:
        # TODO(KB9) · Sprint 2 · Kolay: DELETE /events/{id}/registrations/me — kaydı iptal
        # Ne yapacaksınız: Üyenin kaydını silin. Etkinlik yoksa 404, başlamışsa 400,
        #   kayıt yoksa 404 ("Bu etkinliğe kaydınız yok").
        # Adımlar:
        #   1) Etkinliği bulun (yoksa EventNotFoundError); başladıysa EventAlreadyStartedError.
        #   2) KB8'deki get_registration ile kaydı bulun; yoksa NotRegisteredError.
        #   3) self.events.delete(registration)
        #   4) Alttaki return satırını silin.
        # Bitti mi?: tests/test_registrations.py → KB9 testleri skip'siz geçer.
        return None
