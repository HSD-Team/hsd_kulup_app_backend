"""QR ile yoklama.

Akış: Yönetici "QR göster"e basar → API 5 dakika geçerli, imzalı bir kod üretir (KB10) →
kod ekranda QR olarak görünür → üye okutur → API kodu ve kaydı kontrol edip yoklamayı
yazar (KB11).
"""

from app.models import User
from app.repositories.event_repository import EventRepository
from app.schemas.event import AttendanceCodeRead, AttendanceRead
from app.services import stub_data


class AttendanceService:
    def __init__(self, events: EventRepository) -> None:
        self.events = events

    def create_code(self, event_id: int) -> AttendanceCodeRead:
        # TODO(KB10) · Sprint 2 · Orta: POST /events/{id}/attendance-code — QR kodu
        # Ne yapacaksınız: Etkinlik varsa onun için kısa ömürlü bir yoklama kodu üretin.
        #   Şu an sahte bir kod dönüyor.
        # Adımlar:
        #   1) Önce core/security.py'deki create_attendance_token'ı yazın (TODO(KB10)).
        #   2) Etkinliği bulun; yoksa EventNotFoundError.
        #   3) code, expires_at = create_attendance_token(event_id)
        #      return AttendanceCodeRead(code=code, expires_at=expires_at)
        #   4) Alttaki stub satırını silin.
        # Bitti mi?: tests/test_attendance.py → KB10 testleri skip'siz geçer.
        return stub_data.attendance_code()

    def check_in(self, event_id: int, user: User, code: str) -> AttendanceRead:
        # TODO(KB11) · Sprint 2 · Zor: POST /events/{id}/attendance — QR ile yoklama
        # Ne yapacaksınız: Okutulan kodu doğrulayıp üyenin yoklamasını yazın. Kurallar sırayla:
        #   etkinlik yoksa 404 · kod geçersizse ya da süresi dolmuşsa 400 · üye etkinliğe kayıtlı
        #   değilse 404 · yoklaması zaten alındıysa 409. Şu an sahte veri dönüyor.
        # Adımlar:
        #   1) Önce core/security.py'deki check_attendance_token'ı yazın (TODO(KB11)).
        #   2) Etkinliği bulun; yoksa EventNotFoundError.
        #   3) check_attendance_token(code, event_id)  → kod kötüyse hatayı o fırlatır.
        #   4) KB8'deki get_registration ile kayda bakın; yoksa NotRegisteredError.
        #   5) repositories/event_repository.py'ye get_attendance ekleyin (get_registration'ın
        #      aynısı, Attendance için). Yoklama varsa AlreadyAttendedError.
        #   6) attendance = Attendance(event=event, user_id=user.id)
        #      self.events.add(attendance); return AttendanceRead.model_validate(attendance)
        #   7) Alttaki stub satırını silin.
        # Bitti mi?: tests/test_attendance.py → KB11 testleri skip'siz geçer.
        return stub_data.attendance(event_id, user.id)
