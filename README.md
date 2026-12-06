# HSD Kulüp API

Kulüp uygulamasının backend'i: giriş ve profil, etkinlikler ve kayıt, QR yoklama, duyurular ve bildirim, proje ve birim vitrini.
FastAPI + SQLAlchemy + Alembic + PostgreSQL ile yazıldı. Mobil uygulama [HSD-Team/hsd_kulup_app](https://github.com/HSD-Team/hsd_kulup_app) reposundadır.

Bu proje **bilerek eksik**: iskelet, tablolar, giriş sistemi ve örnek bir uç nokta (`GET /projects`) hazır. Diğer uç noktalar Sprint 0 **stub**'ı olarak çalışıyor: şema gerçek, veri sahte. Mobil ekip ilk günden gerçek adrese bağlanır; siz de sprint sprint arkadaki gerçek kodu yazarsınız.

- Görevler ve sprint planı: [GOREVLER.md](GOREVLER.md)
- API sözleşmesi, örnek JSON'lar ve hata mesajları: [docs/api.md](docs/api.md)

## Nasıl çalıştırılır? (Windows)

Python 3.12 ya da üstü gerekir. Proje klasöründe sırayla:

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
alembic upgrade head
python -m app.seed
fastapi dev app/main.py --host 0.0.0.0
```

macOS/Linux'ta farklı olan iki satır: `source .venv/bin/activate` ve `cp .env.example .env`.

Sonra tarayıcıda http://127.0.0.1:8000/docs adresini açın. **Authorize** butonuna `admin@hsd.dev` / `123456` (yönetici) ya da `uye@hsd.dev` / `123456` (üye) yazıp deneyin.

- Android emülatöründeki uygulama API'ye `http://10.0.2.2:8000` adresinden ulaşır.
- `--host 0.0.0.0`, aynı ağdaki gerçek bir telefonun da API'ye ulaşabilmesi içindir. Okul Wi-Fi'ı cihazları birbirinden ayırıyorsa telefonun hotspot'unu kullanın.
- `.env.example`'daki değerler yalnızca kendi bilgisayarınız içindir. Sunucuda `SECRET_KEY` ve şifreleri mutlaka değiştirin.

## Testler

```powershell
pytest -q
ruff check .
```

Görevlerin testleri hazırdır ama `skip` ile kapatılmıştır. Görevi bitirince testin üstündeki `@pytest.mark.skip(...)` satırını silersiniz. Dosyada başka skip kalmadıysa en üstteki `import pytest` kullanılmaz hâle gelir; `ruff check .` bunu söyler (F401), o satırı da silin.

## Docker ile (PostgreSQL)

```powershell
copy .env.example .env
docker compose up --build -d
docker compose exec api python -m app.seed
```

API açılırken tabloları kendisi kurar (`alembic upgrade head`). Kapatmak için `docker compose down`; veritabanını da silmek için `-v` ekleyin. Yedek almak için: `docker compose exec db pg_dump -U postgres hsd > yedek.sql`.

## Şu an ne çalışıyor?

| Hazır (gerçek veri) | Stub (sahte veri) |
|---|---|
| `GET /health`, `POST /auth/login`, `GET /users/me`, `GET /projects` | Geri kalan her şey; hangi görevin hangi uç noktayı gerçek yaptığı [docs/api.md](docs/api.md#liste)'de |

Stub cevapları kolay tanınır: başlıklarda "(sahte)" yazar, oluşturulmuş gibi dönen kayıtların `id`'si 0'dır ve hiçbir şey kaydedilmez.

## Klasörler

```
app/
  main.py              uygulama, CORS ve hata handler'ları
  api/deps.py          bağımlılıklar: oturum → repository → service; giriş ve yönetici kontrolü
  api/routers/         uç noktalar (adres ve şema hazır, değişmez)
  services/            iş kuralları; errors.py hata sınıfları; stub_data.py Sprint 0'ın sahte verisi
  repositories/        veritabanı sorguları
  models/              tablolar: users, events, registrations, attendances, announcements,
                       units, unit_members, projects
  schemas/             istek ve cevap şekilleri (Pydantic)
  core/                ayarlar (config.py), şifre, giriş token'ı ve QR kodu (security.py)
  db/session.py        veritabanı bağlantısı
  seed.py              yönetici, deneme üyesi ve örnek veriler
alembic/               veritabanı migration'ları
tests/                 testler
docs/api.md            API sözleşmesi
```

## Katman kuralları

- **Router** veritabanına dokunmaz; işi service'e verir.
- **Service** `HTTPException` fırlatmaz; `services/errors.py`'deki hataları fırlatır. `main.py` bunları 404 / 409 / 400 / 401 cevabına çevirir.
- **Repository** iş kuralı içermez; yalnızca sorgu yazar.
- Hata cevabı her zaman `{"detail": "Türkçe mesaj"}` biçimindedir.
- Bir modeli değiştirdiyseniz migration da yazın: `alembic revision --autogenerate -m "ne değişti"`. Unutursanız `tests/test_migrations.py` kırmızı olur.

## Branch'ler

- `main`: yayındaki sürüm. Yalnızca sprint sonunda `develop`'tan PR ile güncellenir.
- `develop`: entegrasyon. Bütün görev PR'ları buraya açılır.
- `feature/<issue-no>-<kisa-ad>`: her görev kendi branch'inde (ör. `feature/42-event-registration`).
