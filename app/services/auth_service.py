"""Giriş ve kayıt iş kuralları."""

from app.core.security import create_access_token, verify_password
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate, UserRead
from app.services import stub_data
from app.services.errors import InvalidCredentialsError


class AuthService:
    def __init__(self, users: UserRepository) -> None:
        self.users = users

    def login(self, email: str, password: str) -> str:
        """Bilgiler doğruysa erişim token'ı döndürür."""
        user = self.users.get_by_email(email.strip().lower())
        if user is None or not verify_password(password, user.hashed_password):
            raise InvalidCredentialsError("E-posta veya şifre hatalı")
        return create_access_token(user.id)

    def register(self, data: UserCreate) -> UserRead:
        # TODO(KB1) · Sprint 1 · Kolay: POST /auth/register ile kayıt
        # Ne yapacaksınız: Yeni kullanıcıyı "member" rolüyle kaydedin; e-posta kayıtlıysa 409.
        #   Şu an sahte veri dönüyor (Sprint 0 stub'ı): hiçbir şey kaydedilmiyor.
        # Adımlar:
        #   1) E-postayı küçük harfe çevirin: email = data.email.lower()
        #   2) self.users.get_by_email(email) ile bakın; kayıtlıysa
        #      EmailAlreadyRegisteredError fırlatın (services/errors.py'de hazır).
        #   3) Şifreyi hash'leyin (core/security.py → hash_password) ve kaydedin:
        #        user = self.users.add(email, hash_password(data.password), data.full_name.strip())
        #   4) return UserRead.model_validate(user)
        #   5) Alttaki stub satırını silin.
        # Bitti mi?: tests/test_auth.py → KB1 testlerinin skip satırlarını silin; geçerler.
        return stub_data.registered_user(data)
