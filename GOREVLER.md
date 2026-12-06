# Görevler — Kulüp API (Backend)

İskelet hazır; uç noktaların çoğu Sprint 0 stub'ı olarak sahte veri döndürüyor. Her stub bir görev.
Hangi sprintteyseniz o sprintin görevlerinden birini alın; aynı görevi iki kişi almasın.
Mobil ekipteki eşinizle (Eşi sütunu) aynı sözleşmeye bakarak çalışın.

## 3 adımda başla

1. Projeyi çalıştırın ([README → Nasıl çalıştırılır?](README.md#nasıl-çalıştırılır-windows)) ve `pytest -q` ile testlerin geçtiğini görün.
2. Sprint panosundan (GitHub Projects) bir görev alın. Issue yoksa başlığı görev kodu ve adı olan bir issue açın (ör. `KB8: Etkinliğe kayıt`).
3. Kodda görevin etiketini arayın (VS Code: `Ctrl+Shift+F` → `TODO(KB8)`). Yorumdaki adımları izleyin.

Görevin testleri hazırdır ama `@pytest.mark.skip` ile kapalıdır. Görevi bitirince o satırları silin; testler geçiyorsa görev tamamdır.
Dosyada başka skip kalmadıysa en üstteki `import pytest` artık kullanılmaz; `ruff check .` bunu söyler (F401), o satırı da silin.

## Sprint 0 (15. hafta) · Kurulum ve sözleşme

### KB0 · Ortak: kurulum ve sözleşme onayı
- **Herkes:** Projeyi SQLite ile ve Docker ile bir kez çalıştırın. `/docs`'ta yönetici ve üye olarak giriş yapıp birkaç uç noktayı deneyin.
- **Modül çiftleri:** [docs/api.md](docs/api.md)'yi mobildeki eşinizle okuyun. Alan adı, hata mesajı ya da yeni bir alan isteği varsa şimdi konuşun. İki ekip lideri onaylayınca belge kesinleşir.
- **Ekip lideri:** `develop` branch'ini açın ve korumaya alın (PR + 1 onay + CI yeşil). Görevlerden issue'lar açıp sprint panosuna dizin; her sprint bir milestone.
- **Sprint 0 kararı:** Geliştirme ve yayın sunucusu nerede olacak? (Docker, PostgreSQL ve HTTPS şart.)
- **Bitti mi?** Sözleşme onaylı, pano dolu, herkesin bilgisayarında `pytest -q` yeşil.

## Görev tablosu

| Kod | Sprint | Zorluk | Görev | Dosya | Eşi (mobil) |
|---|---|---|---|---|---|
| KB1 | 1 | Kolay | `POST /auth/register` | `services/auth_service.py` | KM2 |
| KB2 | 1 | Kolay | `PATCH /users/me` | `services/user_service.py` | KM4 |
| KB3 | 1 | Orta | `GET /units`: birimler ve ekip üyeleri | `services/showcase_service.py` + repository | KM5 |
| KB4 | 1 | ⭐ Ekstra | `PATCH /users/{id}/role` | `services/user_service.py` | — |
| KB5 | 2 | Orta | `GET /events`: yaklaşan etkinlikler, sayfalama | `services/event_service.py` + repository | KM6 |
| KB6 | 2 | Kolay | `GET /events/{id}` | `services/event_service.py` | KM6 |
| KB7 | 2 | Kolay | `POST /events` (yönetici) | `services/event_service.py` | KM11 |
| KB8 | 2 | Orta | `POST /events/{id}/registrations`: kontenjan ve tekrar kayıt | `services/registration_service.py` + repository | KM7 |
| KB9 | 2 | Kolay | `DELETE /events/{id}/registrations/me` | `services/registration_service.py` | KM7 |
| KB10 | 2 | Orta | `POST /events/{id}/attendance-code`: 5 dakikalık QR kodu | `core/security.py`, `services/attendance_service.py` | KM8 |
| KB11 | 2 | Zor | `POST /events/{id}/attendance`: QR ile yoklama | `core/security.py`, `services/attendance_service.py` + repository | KM9 |
| KB12 | 3 | Kolay | `GET /announcements` | `services/announcement_service.py` + repository | KM10 |
| KB13 | 3 | Orta | `POST /announcements` (yönetici) | `services/announcement_service.py` | KM11 |
| KB14 | 3 | Orta | Yeni duyuruda FCM bildirimi | `services/notification_service.py`, `main.py` | KM12 |
| KB15 | 3 | Orta | `PATCH` ve `DELETE /events/{id}` (yönetici) | `services/event_service.py` | KM11 |
| KB16 | 3 | Kolay | `/health` veritabanını da kontrol etsin; stub'ları temizle | `api/routers/health.py` | — |

## Görev kartları

### KB1 · `POST /auth/register`
- **Ne?** Yeni üyeyi `member` rolüyle kaydetmek; e-posta kayıtlıysa 409.
- **Nerede?** `app/services/auth_service.py` → `TODO(KB1)`
- **Bitti mi?** `tests/test_auth.py` → iki KB1 testi skip'siz geçer.
- **İpucu:** E-postayı küçük harfe çevirerek kaydedin; girişte de öyle aranıyor.

### KB2 · `PATCH /users/me`
- **Ne?** Giriş yapan kullanıcının adını güncellemek.
- **Nerede?** `app/services/user_service.py` → `TODO(KB2)`
- **Bitti mi?** `tests/test_users.py` → KB2 testi skip'siz geçer.
- **İpucu:** `model_dump(exclude_unset=True)` yalnızca istekte gelen alanları verir.

### KB3 · `GET /units`
- **Ne?** Birimleri, ekip üyeleriyle birlikte ve ada göre sıralı döndürmek.
- **Nerede?** `app/services/showcase_service.py` → `TODO(KB3)` + `repositories/showcase_repository.py`
- **Bitti mi?** `tests/test_showcase.py` → KB3 testleri skip'siz geçer.
- **İpucu:** Hazır olan `list_projects` aynı kalıbın örneği. `selectinload(Unit.members)` N+1 sorgu sorununu önler.

### KB4 ⭐ · Rol değiştirme
- **Ne?** Yöneticinin bir kullanıcıyı `admin` ya da `member` yapması.
- **Nerede?** `app/services/user_service.py` → `TODO(KB4)`
- **Bitti mi?** `tests/test_users.py` → KB4 testleri skip'siz geçer.

### KB5 · `GET /events`
- **Ne?** Henüz başlamamış etkinlikler, en yakını önce, `limit` / `offset` ile sayfa sayfa; her birinde kayıtlı sayısı ve "ben kayıtlı mıyım?".
- **Nerede?** `app/services/event_service.py` → `TODO(KB5)` + `repositories/event_repository.py`
- **Bitti mi?** `tests/test_events.py` → KB5 testleri skip'siz geçer.
- **İpucu:** `EventRead.of(event, user.id)` kayıtlı sayısını ve `is_registered`'ı kendisi doldurur.

### KB6 · `GET /events/{id}`
- **Ne?** Tek bir etkinliğin detayı; yoksa 404.
- **Nerede?** `app/services/event_service.py` → `TODO(KB6)`
- **Bitti mi?** `tests/test_events.py` → KB6 testleri skip'siz geçer.

### KB7 · `POST /events`
- **Ne?** Yöneticinin etkinlik eklemesi; tarihi geçmişteyse 400.
- **Nerede?** `app/services/event_service.py` → `TODO(KB7)`
- **Bitti mi?** `tests/test_events.py` → KB7 testleri skip'siz geçer.
- **İpucu:** Tarihleri `datetime.now(UTC)` ile karşılaştırın; saat dilimi olmayan tarihle karşılaştırma hata verir.

### KB8 · Etkinliğe kayıt
- **Ne?** Üyeyi etkinliğe kaydetmek. Sırayla: etkinlik yoksa 404, başlamışsa 400, zaten kayıtlıysa 409, kontenjan doluysa 409.
- **Nerede?** `app/services/registration_service.py` → `TODO(KB8)` + `repositories/event_repository.py`
- **Bitti mi?** `tests/test_registrations.py` → KB8 testleri skip'siz geçer.
- **İpucu:** Veritabanındaki unique kısıt (aynı üye + aynı etkinlik) son güvencedir; ama kullanıcıya anlaşılır 409'u service vermeli.

### KB9 · Kaydı iptal
- **Ne?** Üyenin kendi kaydını silmesi; kaydı yoksa 404.
- **Nerede?** `app/services/registration_service.py` → `TODO(KB9)`
- **Bitti mi?** `tests/test_registrations.py` → KB9 testleri skip'siz geçer.

### KB10 · QR kodu üretmek
- **Ne?** Yöneticinin ekranda göstereceği, etkinliğe özel ve 5 dakika geçerli imzalı kod.
- **Nerede?** `app/core/security.py` ve `app/services/attendance_service.py` → `TODO(KB10)`
- **Bitti mi?** `tests/test_attendance.py` → KB10 testleri skip'siz geçer.
- **İpucu:** Giriş token'ıyla aynı kütüphane (PyJWT). `purpose: "attendance"` alanı iki token'ın birbirinin yerine kullanılmasını engeller.

### KB11 · QR ile yoklama
- **Ne?** Okutulan kodu doğrulayıp yoklamayı yazmak. Süresi dolmuş, bozuk ya da başka etkinliğin kodu 400; kayıtsız üye 404; ikinci yoklama 409.
- **Nerede?** `app/core/security.py` ve `app/services/attendance_service.py` → `TODO(KB11)` + `repositories/event_repository.py`
- **Bitti mi?** `tests/test_attendance.py` → KB11 testleri skip'siz geçer.
- **İpucu:** `jwt.ExpiredSignatureError`, `jwt.InvalidTokenError`'ın alt sınıfıdır; önce o yakalanmalı. İsteyene ek fikir: QR'ı 30 saniyede bir yenileyerek ekran fotoğrafıyla uzaktan yoklama verilmesini zorlaştırın.

### KB12 · `GET /announcements`
- **Ne?** Duyurular, en yenisi önce, sayfa sayfa.
- **Nerede?** `app/services/announcement_service.py` → `TODO(KB12)` + `repositories/announcement_repository.py`
- **Bitti mi?** `tests/test_announcements.py` → KB12 testleri skip'siz geçer.

### KB13 · `POST /announcements`
- **Ne?** Yöneticinin duyuru yayınlaması. Bildirimi router zaten arka planda tetikliyor.
- **Nerede?** `app/services/announcement_service.py` → `TODO(KB13)`
- **Bitti mi?** `tests/test_announcements.py` → KB13 testi skip'siz geçer.

### KB14 · FCM bildirimi
- **Ne?** `FCM_ENABLED=true` iken yeni duyuruda `announcements` topic'ine bildirim göndermek.
- **Nerede?** `app/services/notification_service.py` → `TODO(KB14)` ve `app/main.py` (lifespan)
- **Bitti mi?** `tests/test_notifications.py` → KB14 testleri skip'siz geçer. Mobil eşinizin telefonuna bildirim gelir.
- **İpucu:** Mobil grupla aynı Firebase projesini kullanın; servis hesabı JSON'u asla repoya girmez.

### KB15 · Etkinliği değiştirmek ve silmek
- **Ne?** Yöneticinin etkinliği güncellemesi (yalnızca gönderilen alanlar) ve silmesi. Kontenjan kayıtlı sayısının altına inemez.
- **Nerede?** `app/services/event_service.py` → `TODO(KB15)`
- **Bitti mi?** `tests/test_events.py` → KB15 testleri skip'siz geçer.

### KB16 · Sağlık kontrolü ve temizlik
- **Ne?** `/health` veritabanına da `SELECT 1` göndersin; veritabanı kapalıysa 503 dönsün. Bütün stub'lar bitince `services/stub_data.py`'yi silin.
- **Nerede?** `app/api/routers/health.py` → `TODO(KB16)`
- **Bitti mi?** `tests/test_health.py` → KB16 testi skip'siz geçer; `grep -r stub_data app` hiçbir şey bulmaz.

## Yayın (22. hafta)

Kod görevi yok; ekipçe yapılır:
- Sunucuda `.env`: güçlü bir `SECRET_KEY` (`python -c "import secrets; print(secrets.token_hex(32))"`), yeni yönetici şifresi, `DEMO_MEMBER_PASSWORD` boş, `CORS_ORIGINS` yalnızca kendi adresiniz.
- `docker compose up --build -d` → `/health` `{"status": "ok", "database": "ok"}` diyor mu?
- İlk yedeği alın (README → Docker) ve yedekten geri yüklemeyi bir kez deneyin.
- `develop` → `main` PR'ı, sürüm notlarıyla.

## PR açarken

```powershell
git switch develop
git pull
git switch -c feature/42-event-registration      # feature/<issue-no>-<kisa-ad>
```

Kodu yazıp testlerin skip satırlarını sildikten sonra:

```powershell
pytest -q
ruff check .
git add app tests
git commit -m "feat(KB8): etkinliğe kayıt"
git push -u origin feature/42-event-registration
```

- PR'ı **`develop`'a** açın. Başlık görev kodu ve adı olsun: `KB8: Etkinliğe kayıt`.
- Açıklamaya `Closes #42` yazın. Sözleşme değiştiyse (alan, adres, hata mesajı) `entegrasyon` etiketi ekleyin ve mobil ekibe haber verin.
- Bir ekip arkadaşınız onaylayınca **Squash and merge** ile birleştirin.
- Conflict çıkarsa: `git switch develop`, `git pull`, `git switch -`, `git merge develop`. Çözün, `pytest -q` çalıştırın, sonra commit ve push.
