"""Profil ve rol uç noktaları."""

from fastapi import APIRouter

from app.api.deps import AdminDep, CurrentUserDep, UserServiceDep
from app.models import User
from app.schemas.user import RoleUpdate, UserRead, UserUpdate

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserRead)
def read_me(user: CurrentUserDep) -> User:
    """Token'ın sahibi olan kullanıcıyı döndürür."""
    return user


@router.patch("/me", response_model=UserRead)
def update_me(data: UserUpdate, user: CurrentUserDep, service: UserServiceDep) -> UserRead:
    """Profil güncelleme. KB2 görevine kadar sahte veri döner."""
    return service.update_me(user, data)


@router.patch("/{user_id}/role", response_model=UserRead)
def change_role(
    user_id: int, data: RoleUpdate, admin: AdminDep, service: UserServiceDep
) -> UserRead:
    """Yönetici bir kullanıcının rolünü değiştirir. KB4 ⭐ görevine kadar sahte veri döner."""
    return service.change_role(user_id, data)
