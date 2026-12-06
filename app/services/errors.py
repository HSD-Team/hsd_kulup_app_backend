"""İş kuralı hataları.

Service katmanı HTTPException fırlatmaz; bu hataları fırlatır. main.py'deki
exception handler'lar bunları HTTP cevabına çevirir:

    NotFoundError → 404, ConflictError → 409,
    BusinessRuleError → 400, InvalidCredentialsError → 401

Yeni bir hata gerekirse uygun temel sınıftan türetin; yeni handler yazmanız gerekmez.
"""


class NotFoundError(Exception):
    """Aranan kayıt yok (404)."""


class ConflictError(Exception):
    """Kayıt zaten var ya da başka bir kayıtla çakışıyor (409)."""


class BusinessRuleError(Exception):
    """İstek bir iş kuralına uymuyor (400)."""


class InvalidCredentialsError(Exception):
    """Giriş bilgileri hatalı (401)."""


# ---------------------------------------------------------------- Kullanıcılar


class EmailAlreadyRegisteredError(ConflictError):
    def __init__(self, message: str = "Bu e-posta zaten kayıtlı") -> None:
        super().__init__(message)


class UserNotFoundError(NotFoundError):
    def __init__(self, message: str = "Kullanıcı bulunamadı") -> None:
        super().__init__(message)


# ---------------------------------------------------------------- Etkinlikler


class EventNotFoundError(NotFoundError):
    def __init__(self, message: str = "Etkinlik bulunamadı") -> None:
        super().__init__(message)


class EventInPastError(BusinessRuleError):
    """Yeni ya da değiştirilen etkinliğin tarihi geçmişte."""

    def __init__(self, message: str = "Etkinlik tarihi geçmişte olamaz") -> None:
        super().__init__(message)


class EventAlreadyStartedError(BusinessRuleError):
    """Başlamış ya da bitmiş etkinliğe kayıt olunamaz, kayıt iptal edilemez."""

    def __init__(self, message: str = "Etkinlik başladı; kayıt işlemi yapılamaz") -> None:
        super().__init__(message)


class EventFullError(ConflictError):
    def __init__(self, message: str = "Kontenjan dolu") -> None:
        super().__init__(message)


class CapacityTooSmallError(ConflictError):
    def __init__(self, message: str = "Kontenjan kayıtlı kişi sayısından az olamaz") -> None:
        super().__init__(message)


class AlreadyRegisteredError(ConflictError):
    def __init__(self, message: str = "Bu etkinliğe zaten kayıtlısınız") -> None:
        super().__init__(message)


class NotRegisteredError(NotFoundError):
    def __init__(self, message: str = "Bu etkinliğe kaydınız yok") -> None:
        super().__init__(message)


# ---------------------------------------------------------------- QR yoklama


class InvalidQrError(BusinessRuleError):
    def __init__(self, message: str = "QR kodu geçersiz") -> None:
        super().__init__(message)


class QrExpiredError(BusinessRuleError):
    def __init__(self, message: str = "QR kodunun süresi doldu") -> None:
        super().__init__(message)


class AlreadyAttendedError(ConflictError):
    def __init__(self, message: str = "Yoklamanız zaten alındı") -> None:
        super().__init__(message)
