"""Bildirimler.

Şimdilik yalnızca terminale bir "taslak" satırı yazar. Gerçek gönderimi KB14 görevi yazacak.
"""

import logging

logger = logging.getLogger(__name__)

# Mobil uygulama bu konuya (topic) abone olur. İki tarafta da adı aynı olmalı.
ANNOUNCEMENTS_TOPIC = "announcements"


def notify_new_announcement(announcement_id: int, title: str, body: str) -> None:
    """Yeni duyuru yayınlanınca çalışır. POST /announcements bunu arka plan işi olarak çağırır."""
    logger.info("Bildirim taslağı: [%s] %s", ANNOUNCEMENTS_TOPIC, title)
    # TODO(KB14) · Sprint 3 · Orta: Yeni duyuruda FCM bildirimi
    # Ne yapacaksınız: settings.fcm_enabled açıksa "announcements" topic'ine bildirim gönderin.
    #   Mobil ekip (KM12) bildirime dokununca duyurunun detayını açacak.
    # Adımlar:
    #   1) requirements.txt'e firebase-admin ekleyin. Firebase konsolundan servis hesabı
    #      JSON'unu indirin ve yolunu GOOGLE_APPLICATION_CREDENTIALS ortam değişkenine yazın
    #      (PowerShell: $env:GOOGLE_APPLICATION_CREDENTIALS = "C:\...\servis.json").
    #      Dosyayı repoya koymayın; .gitignore'da var.
    #   2) main.py'deki lifespan içinde yalnızca settings.fcm_enabled açıksa
    #      firebase_admin.initialize_app() çağırın. Koşulsuz çağırırsanız testler bozulur:
    #      her test uygulamayı yeniden açar, ikinci çağrı "already exists" hatası verir.
    #   3) Burada, settings.fcm_enabled ise:
    #        messaging.send(messaging.Message(
    #            topic=ANNOUNCEMENTS_TOPIC,
    #            notification=messaging.Notification(title=title, body=body),
    #            data={"type": "announcement", "id": str(announcement_id)},
    #        ))
    #      "data" alanı, mobil uygulamaya hangi duyurunun açılacağını söyler.
    # Bitti mi?: pytest -q hâlâ yeşil; FCM_ENABLED=true iken duyuru ekleyince
    #   "announcements"a abone telefona bildirim gelir.
