# HSD Kulüp API — Sözleşme

Mobil ve backend ekipleri bu belgeyi Sprint 0'da birlikte okuyup onaylar (contract-first). Sözleşmede bir değişiklik `entegrasyon` etiketli bir issue ile önerilir ve iki ekip de onaylamadan yapılmaz. Tek doğruluk kaynağı, çalışan API'nin Swagger sayfasıdır (`/docs`); bu belge onun okunaklı özetidir.

- Adres: `http://127.0.0.1:8000`. Android emülatöründen: `http://10.0.2.2:8000`.
- Denemek için tarayıcıda `/docs` sayfasını açın. **Authorize** → `admin@hsd.dev` / `123456` (ya da `uye@hsd.dev` / `123456`).

## Genel kurallar

- JSON alanları `snake_case` yazılır: `starts_at`, `registered_count`.
- Tarihler ISO 8601 ve UTC'dir: `"2026-11-05T18:00:00Z"`. İstekte de saat dilimi zorunludur.
- `/health`, `/auth/login` ve `/auth/register` dışındaki her istekte şu başlık gönderilir: `Authorization: Bearer <access_token>`.
- Hata cevabı her zaman `{"detail": "Türkçe mesaj"}` biçimindedir. İstisna **422** (doğrulama hatası): orada `detail` bir listedir.
- Sayfalama: `?limit=20&offset=0`. `limit` en fazla 50'dir.
- **Stub nedir?** "Durum" sütununda *stub* yazan uç noktalar ilk günden çalışır ve şeması gerçektir ama veri sahtedir: başlıklarda "(sahte)" yazar, oluşturulmuş gibi dönen kayıtların `id`'si 0'dır ve hiçbir şey kaydedilmez. Görevi bitince uç nokta gerçek veritabanını kullanır; adres ve şema değişmez.

## Liste

| Yöntem | Adres | Kim? | Durum |
|---|---|---|---|
| GET | `/health` | Herkes | Hazır (veritabanı kontrolü → KB16) |
| POST | `/auth/login` | Herkes | Hazır |
| POST | `/auth/register` | Herkes | Stub → KB1 |
| GET | `/users/me` | Üye | Hazır |
| PATCH | `/users/me` | Üye | Stub → KB2 |
| PATCH | `/users/{id}/role` | Yönetici | Stub → KB4 ⭐ |
| GET | `/projects` | Üye | Hazır |
| GET | `/units` | Üye | Stub → KB3 |
| GET | `/events` | Üye | Stub → KB5 |
| GET | `/events/{id}` | Üye | Stub → KB6 |
| POST | `/events` | Yönetici | Stub → KB7 |
| PATCH | `/events/{id}` | Yönetici | Stub → KB15 |
| DELETE | `/events/{id}` | Yönetici | Stub → KB15 |
| POST | `/events/{id}/registrations` | Üye | Stub → KB8 |
| DELETE | `/events/{id}/registrations/me` | Üye | Stub → KB9 |
| POST | `/events/{id}/attendance-code` | Yönetici | Stub → KB10 |
| POST | `/events/{id}/attendance` | Üye | Stub → KB11 |
| GET | `/announcements` | Üye | Stub → KB12 |
| POST | `/announcements` | Yönetici | Stub → KB13 (bildirim → KB14) |

Ortak hatalar: token yoksa ya da bozuksa **401** `{"detail": "Giriş yapmanız gerekiyor"}`, süresi dolmuşsa **401** `{"detail": "Oturum süresi doldu"}`, yönetici işleminde üye token'ı varsa **403** `{"detail": "Bu işlem için yönetici olmalısınız"}`.

---

## Giriş ve profil

### POST /auth/login

**Dikkat: gövde JSON değil, form'dur.** E-posta `username` alanında gönderilir (OAuth2 standardı).

```
Content-Type: application/x-www-form-urlencoded

username=uye@hsd.dev&password=123456
```

**200**
```json
{"access_token": "eyJhbGciOi...", "token_type": "bearer"}
```

Token 7 gün geçerlidir. Hata: **401** `{"detail": "E-posta veya şifre hatalı"}`

### POST /auth/register

**İstek**
```json
{"full_name": "Ayşe Yılmaz", "email": "ayse@hsd.dev", "password": "gizli123"}
```

**201**
```json
{"id": 7, "email": "ayse@hsd.dev", "full_name": "Ayşe Yılmaz", "role": "member"}
```

Kayıt token döndürmez; ardından `/auth/login` yapılır. Hata: **409** `{"detail": "Bu e-posta zaten kayıtlı"}`

### GET /users/me · PATCH /users/me

**200**
```json
{"id": 7, "email": "ayse@hsd.dev", "full_name": "Ayşe Yılmaz", "role": "member"}
```

PATCH gövdesi yalnızca değişecek alanları içerir: `{"full_name": "Ayşe Y."}`. Cevap güncel kullanıcıdır.

### PATCH /users/{id}/role ⭐

`{"role": "admin"}` ya da `{"role": "member"}`. Hata: **404** `{"detail": "Kullanıcı bulunamadı"}`

---

## Vitrin

### GET /projects

**200**
```json
[
  {
    "id": 1,
    "name": "Kulüp Uygulaması",
    "summary": "Etkinlikler, QR yoklama, duyurular ve vitrin.",
    "repo_url": "https://github.com/HSD-Team/hsd_kulup_app",
    "unit_name": "Mobil"
  }
]
```

### GET /units

Birimler ada göre sıralıdır; üyeler eklenme sırasıyla gelir.

**200**
```json
[
  {
    "id": 1,
    "name": "Mobil",
    "description": "Flutter ile kulübün uygulamasını yazan birim.",
    "members": [
      {"id": 1, "full_name": "Elif Kaya", "title": "Birim lideri"},
      {"id": 2, "full_name": "Can Demir", "title": "Üye"}
    ]
  }
]
```

---

## Etkinlikler ve kayıt

### GET /events

Henüz başlamamış etkinlikler, en yakını önce. `?limit=20&offset=0`

**200**
```json
[
  {
    "id": 3,
    "title": "Flutter Atölyesi",
    "description": "Sıfırdan ilk Flutter uygulaması.",
    "location": "B Blok 201",
    "starts_at": "2026-11-05T15:00:00Z",
    "capacity": 30,
    "registered_count": 12,
    "is_registered": true
  }
]
```

`is_registered`: isteği atan üye bu etkinliğe kayıtlı mı?

### GET /events/{id}

Aynı şekil, tek nesne. Hata: **404** `{"detail": "Etkinlik bulunamadı"}`

### POST /events (yönetici)

**İstek**
```json
{
  "title": "Flutter Atölyesi",
  "description": "Sıfırdan ilk Flutter uygulaması.",
  "location": "B Blok 201",
  "starts_at": "2026-11-05T15:00:00Z",
  "capacity": 30
}
```

**201** → etkinlik (yukarıdaki şekil). Hata: **400** `{"detail": "Etkinlik tarihi geçmişte olamaz"}`

### PATCH /events/{id} · DELETE /events/{id} (yönetici)

PATCH gövdesi yalnızca değişecek alanları içerir; cevap güncel etkinliktir. DELETE **204** döner, etkinliğin kayıtları ve yoklamaları da silinir.

Hatalar: **404** etkinlik yok · **400** yeni tarih geçmişte · **409** `{"detail": "Kontenjan kayıtlı kişi sayısından az olamaz"}`

### POST /events/{id}/registrations

Gövde yok. **201**
```json
{"event_id": 3, "user_id": 7, "created_at": "2026-11-01T09:30:00Z"}
```

| Durum | Cevap |
|---|---|
| Etkinlik yok | 404 `Etkinlik bulunamadı` |
| Etkinlik başlamış | 400 `Etkinlik başladı; kayıt işlemi yapılamaz` |
| Zaten kayıtlı | 409 `Bu etkinliğe zaten kayıtlısınız` |
| Kontenjan dolu | 409 `Kontenjan dolu` |

### DELETE /events/{id}/registrations/me

**204**. Hatalar: **404** `Bu etkinliğe kaydınız yok` · **400** etkinlik başlamış

---

## QR yoklama

1. Yönetici etkinlik ekranında "QR göster"e basar → `POST /events/{id}/attendance-code`
2. Uygulama `code` metnini QR olarak gösterir (`qr_flutter`).
3. Üye QR'ı okutur (`mobile_scanner`) → `POST /events/{id}/attendance` ile `{"code": "..."}` gönderir.

### POST /events/{id}/attendance-code (yönetici)

**200**
```json
{"code": "eyJhbGciOi...", "expires_at": "2026-11-05T15:05:00Z"}
```

Kod 5 dakika geçerlidir; süresi dolmadan yenisini isteyin.

### POST /events/{id}/attendance

**İstek** `{"code": "eyJhbGciOi..."}` · **201**
```json
{"event_id": 3, "user_id": 7, "created_at": "2026-11-05T15:02:10Z"}
```

| Durum | Cevap |
|---|---|
| Etkinlik yok | 404 `Etkinlik bulunamadı` |
| Kodun süresi dolmuş | 400 `QR kodunun süresi doldu` |
| Kod bozuk ya da başka etkinliğin | 400 `QR kodu geçersiz` |
| Üye etkinliğe kayıtlı değil | 404 `Bu etkinliğe kaydınız yok` |
| Yoklama zaten alınmış | 409 `Yoklamanız zaten alındı` |

---

## Duyurular ve bildirim

### GET /announcements

En yenisi önce. `?limit=20&offset=0`

**200**
```json
[{"id": 12, "title": "Atölye ertelendi", "body": "Yeni tarih: Cuma 18.00", "created_at": "2026-11-03T08:00:00Z"}]
```

### POST /announcements (yönetici)

**İstek** `{"title": "Atölye ertelendi", "body": "Yeni tarih: Cuma 18.00"}` · **201** → duyuru

Kaydedildikten sonra **FCM bildirimi** gider (KB14):

- Topic: `announcements` (mobil uygulama bu konuya abone olur)
- Bildirim: başlık = duyurunun başlığı, metin = duyurunun metni
- Veri: `{"type": "announcement", "id": "12"}`. Bildirime dokunulunca uygulama bu id'li duyuruyu açar.
