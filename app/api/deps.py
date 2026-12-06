"""Router'ların ortak bağımlılıkları (Depends).

Katmanlar burada birbirine bağlanır:
    veritabanı oturumu → repository → service → router
"""

from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.core.security import decode_access_token
from app.db.session import get_db
from app.models import User
from app.repositories.announcement_repository import AnnouncementRepository
from app.repositories.event_repository import EventRepository
from app.repositories.showcase_repository import ShowcaseRepository
from app.repositories.user_repository import UserRepository
from app.services.announcement_service import AnnouncementService
from app.services.attendance_service import AttendanceService
from app.services.auth_service import AuthService
from app.services.event_service import EventService
from app.services.registration_service import RegistrationService
from app.services.showcase_service import ShowcaseService
from app.services.user_service import UserService

DbDep = Annotated[Session, Depends(get_db)]


# ---------------------------------------------------------------- Kullanıcılar


def get_user_repository(db: DbDep) -> UserRepository:
    return UserRepository(db)


UserRepositoryDep = Annotated[UserRepository, Depends(get_user_repository)]


def get_auth_service(users: UserRepositoryDep) -> AuthService:
    return AuthService(users)


AuthServiceDep = Annotated[AuthService, Depends(get_auth_service)]


def get_user_service(users: UserRepositoryDep) -> UserService:
    return UserService(users)


UserServiceDep = Annotated[UserService, Depends(get_user_service)]


# ---------------------------------------------------------------- Etkinlikler


def get_event_repository(db: DbDep) -> EventRepository:
    return EventRepository(db)


EventRepositoryDep = Annotated[EventRepository, Depends(get_event_repository)]


def get_event_service(events: EventRepositoryDep) -> EventService:
    return EventService(events)


EventServiceDep = Annotated[EventService, Depends(get_event_service)]


def get_registration_service(events: EventRepositoryDep) -> RegistrationService:
    return RegistrationService(events)


RegistrationServiceDep = Annotated[RegistrationService, Depends(get_registration_service)]


def get_attendance_service(events: EventRepositoryDep) -> AttendanceService:
    return AttendanceService(events)


AttendanceServiceDep = Annotated[AttendanceService, Depends(get_attendance_service)]


# ---------------------------------------------------------------- Duyurular ve vitrin


def get_announcement_service(db: DbDep) -> AnnouncementService:
    return AnnouncementService(AnnouncementRepository(db))


AnnouncementServiceDep = Annotated[AnnouncementService, Depends(get_announcement_service)]


def get_showcase_service(db: DbDep) -> ShowcaseService:
    return ShowcaseService(ShowcaseRepository(db))


ShowcaseServiceDep = Annotated[ShowcaseService, Depends(get_showcase_service)]


# ---------------------------------------------------------------- Giriş ve yetki

# /docs sayfasındaki "Authorize" butonu token'ı bu adresten alır.
# auto_error=False: token hiç yoksa hatayı biz, Türkçe mesajla veriyoruz.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login", auto_error=False)


def get_current_user(
    token: Annotated[str | None, Depends(oauth2_scheme)], users: UserRepositoryDep
) -> User:
    """İstekteki token'ın sahibini bulur. Token yoksa ya da geçersizse 401 döner."""
    unauthorized = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Giriş yapmanız gerekiyor",
        headers={"WWW-Authenticate": "Bearer"},
    )
    if token is None:
        raise unauthorized
    try:
        user_id = decode_access_token(token)
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Oturum süresi doldu",
            headers={"WWW-Authenticate": "Bearer"},
        ) from None
    except jwt.InvalidTokenError:
        raise unauthorized from None
    user = users.get(user_id)
    if user is None:
        raise unauthorized
    return user


CurrentUserDep = Annotated[User, Depends(get_current_user)]


def require_admin(user: CurrentUserDep) -> User:
    """Giriş yapan kullanıcı admin değilse 403 döner."""
    if user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Bu işlem için yönetici olmalısınız",
        )
    return user


AdminDep = Annotated[User, Depends(require_admin)]
