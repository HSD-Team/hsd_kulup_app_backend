"""Şifre ve token işlemleri."""

from datetime import UTC, datetime, timedelta

import jwt
from pwdlib import PasswordHash

from app.core.config import settings

ALGORITHM = "HS256"

# Şifreler veritabanına asla açık yazılmaz; argon2 ile hash'lenir.
_password_hash = PasswordHash.recommended()


def hash_password(plain: str) -> str:
    return _password_hash.hash(plain)


def verify_password(plain: str, hashed: str) -> bool:
    return _password_hash.verify(plain, hashed)


def create_access_token(user_id: int) -> str:
    expires_at = datetime.now(UTC) + timedelta(minutes=settings.access_token_minutes)
    # JWT kuralı gereği "sub" (kullanıcı) bir metin olmalıdır.
    payload = {"sub": str(user_id), "exp": expires_at}
    return jwt.encode(payload, settings.secret_key, algorithm=ALGORITHM)


def decode_access_token(token: str) -> int:
    """Token'ı çözer ve içindeki kullanıcı id'sini döndürür.

    Token bozuksa, imzası tutmuyorsa ya da süresi dolmuşsa jwt.InvalidTokenError fırlatır.
    """
    # "sub" zorunlu: içinde kullanıcı olmayan yoklama kodu giriş token'ı yerine kullanılamaz.
    payload = jwt.decode(
        token, settings.secret_key, algorithms=[ALGORITHM], options={"require": ["exp", "sub"]}
    )
    try:
        return int(payload["sub"])
    except ValueError as exc:
        raise jwt.InvalidTokenError("Token'daki kullanıcı geçersiz") from exc


def create_attendance_token(event_id: int) -> tuple[str, datetime]:
    """Bir etkinliğin QR yoklama kodunu üretir: (kod, son geçerlilik zamanı)."""
    # TODO(KB10) · Orta: QR yoklama kodu üretmek
    # Ne yapacaksınız: Etkinliğe özel, imzalı ve kısa ömürlü bir token üretin. Yönetici bunu
    #   ekranda QR olarak gösterecek.
    # Adımlar:
    #   1) Son geçerlilik zamanı:
    #        expires_at = datetime.now(UTC) + timedelta(minutes=settings.attendance_code_minutes)
    #   2) Token'ın içeriği (payload):
    #        {"event_id": event_id, "purpose": "attendance", "exp": expires_at}
    #      "purpose" alanı, bu kodun giriş token'ı yerine kullanılmasını engeller.
    #   3) İmzalayın ve ikisini birlikte döndürün:
    #        return jwt.encode(payload, settings.secret_key, algorithm=ALGORITHM), expires_at
    #   4) services/attendance_service.py'deki TODO(KB10)'a geçin.
    raise NotImplementedError("KB10")


def check_attendance_token(token: str, event_id: int) -> None:
    """QR kodu bu etkinliğe ait ve geçerliyse hiçbir şey yapmaz; değilse hata fırlatır."""
    # TODO(KB11) · Zor: QR kodunu doğrulamak (1. kısım)
    # Ne yapacaksınız: Kodu çözün; süresi dolmuşsa QrExpiredError, bozuksa, başka etkinliğe
    #   aitse ya da yoklama kodu değilse InvalidQrError fırlatın.
    # Adımlar:
    #   1) Hataları import edin: from app.services.errors import InvalidQrError, QrExpiredError
    #   2) try: payload = jwt.decode(token, settings.secret_key, algorithms=[ALGORITHM])
    #      except jwt.ExpiredSignatureError: raise QrExpiredError() from None
    #      except jwt.InvalidTokenError: raise InvalidQrError() from None
    #      (ExpiredSignatureError, InvalidTokenError'ın alt sınıfıdır; önce o yakalanmalı.)
    #   3) payload.get("purpose") != "attendance" ya da payload.get("event_id") != event_id
    #      ise: raise InvalidQrError()
    #   4) services/attendance_service.py'deki TODO(KB11)'e geçin.
    raise NotImplementedError("KB11")
