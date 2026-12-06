"""Profil ve rol iş kuralları."""

from app.models import User
from app.repositories.user_repository import UserRepository
from app.schemas.user import RoleUpdate, UserRead, UserUpdate
from app.services import stub_data


class UserService:
    def __init__(self, users: UserRepository) -> None:
        self.users = users

    def update_me(self, user: User, data: UserUpdate) -> UserRead:
        # TODO(KB2) · Sprint 1 · Kolay: PATCH /users/me ile profil güncelleme
        # Ne yapacaksınız: Giriş yapan kullanıcının adını güncelleyin. Şu an sahte veri dönüyor:
        #   cevap doğru görünür ama hiçbir şey kaydedilmez.
        # Adımlar:
        #   1) Yalnızca gönderilen alanları alın: changes = data.model_dump(exclude_unset=True)
        #      (İstekte olmayan alanlar sözlüğe girmez; null gönderilen alan girer.)
        #   2) full_name gönderildiyse ve None değilse:
        #        user.full_name = changes["full_name"].strip()
        #   3) Kaydedin ve döndürün: return UserRead.model_validate(self.users.save(user))
        #   4) Alttaki stub satırını silin.
        # Bitti mi?: tests/test_users.py → KB2 testleri skip'siz geçer.
        return stub_data.updated_user(user, data)

    def change_role(self, user_id: int, data: RoleUpdate) -> UserRead:
        # TODO(KB4) · Sprint 1 · ⭐ Ekstra: Yönetici bir üyenin rolünü değiştirir
        # Ne yapacaksınız: PATCH /users/{id}/role ile bir kullanıcıyı admin ya da member yapın.
        # Adımlar:
        #   1) user = self.users.get(user_id); yoksa UserNotFoundError fırlatın.
        #   2) user.role = data.role; kaydedin (self.users.save) ve UserRead döndürün.
        #   3) Alttaki stub satırını silin.
        # Bitti mi?: tests/test_users.py → KB4 testleri skip'siz geçer.
        return stub_data.user_with_role(user_id, data.role)
