"""KB14 testleri. firebase-admin, KB14 görevinde requirements.txt'e eklenir."""

import pytest

from app.core.config import settings
from app.services.notification_service import notify_new_announcement


@pytest.mark.skip(reason="KB14 görevi")
def test_notification_goes_to_announcements_topic(monkeypatch):
    from firebase_admin import messaging

    sent = []
    # Gerçek bildirim gitmesin: messaging.send yerine listeye ekleyen bir fonksiyon koyuyoruz.
    # Bu yüzden kodda messaging.send(...) biçimini kullanın.
    monkeypatch.setattr(messaging, "send", lambda message: sent.append(message))
    monkeypatch.setattr(settings, "fcm_enabled", True)

    notify_new_announcement(5, "Atölye ertelendi", "Yeni tarih: Cuma")

    [message] = sent
    assert message.topic == "announcements"
    assert message.notification.title == "Atölye ertelendi"
    assert message.data == {"type": "announcement", "id": "5"}


@pytest.mark.skip(reason="KB14 görevi")
def test_no_notification_when_fcm_is_disabled(monkeypatch):
    from firebase_admin import messaging

    def fail(message):
        raise AssertionError("FCM kapalıyken bildirim gönderilmemeli")

    monkeypatch.setattr(messaging, "send", fail)
    monkeypatch.setattr(settings, "fcm_enabled", False)

    notify_new_announcement(5, "Başlık", "Metin")
