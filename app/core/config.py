"""Uygulama ayarları.

Değerler önce ortam değişkenlerinden, sonra proje kökündeki .env dosyasından okunur.
Örnek değerler için .env.example dosyasına bakın.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "HSD Kulüp API"
    database_url: str = "sqlite:///./kulup.db"
    # Token'ları imzalayan gizli anahtar. Varsayılanı yok: .env içinde mutlaka olmalı.
    secret_key: str
    # Mobil uygulama her açılışta yeniden giriş istemesin diye token 7 gün geçerli.
    access_token_minutes: int = 60 * 24 * 7
    # QR yoklama kodunun geçerli kaldığı süre (dakika).
    attendance_code_minutes: int = 5
    # Mobil uygulama Chrome'da (web) çalışırken API'ye bu adreslerden istek atabilir.
    cors_origins: list[str] = ["*"]
    # seed.py ilk yöneticiyi ve deneme üyesini bu bilgilerle oluşturur.
    # Şifre boşsa o kullanıcı oluşturulmaz.
    first_admin_email: str = "admin@hsd.dev"
    first_admin_password: str | None = None
    demo_member_email: str = "uye@hsd.dev"
    demo_member_password: str | None = None
    # KB14 görevi: true olunca yeni duyuruda telefona bildirim gönderilir.
    fcm_enabled: bool = False


settings = Settings()
