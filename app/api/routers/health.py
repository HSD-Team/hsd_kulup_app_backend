"""Sunucunun ayakta olup olmadığını söyleyen en basit uç nokta."""

from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health")
def health() -> dict[str, str]:
    # TODO(KB16) · Sprint 3 · Kolay: Sağlık kontrolü veritabanını da sınasın
    # Ne yapacaksınız: Yayında sunucu ayakta ama veritabanı kapalıysa bunu görmek isteriz.
    # Adımlar:
    #   1) Fonksiyona veritabanı oturumunu alın: def health(db: DbDep) -> ...
    #      (DbDep'i app.api.deps'ten import edin.)
    #   2) try: db.execute(text("SELECT 1"))  (text'i sqlalchemy'den import edin)
    #      except SQLAlchemyError: database = "down" ; başarılıysa database = "ok"
    #   3) Veritabanı ayaktaysa {"status": "ok", "database": "ok"} döndürün. Değilse 503
    #      dönün: JSONResponse(status_code=503, content={"status": "down", "database": "down"})
    # Bitti mi?: tests/test_health.py → KB16 testi skip'siz geçer.
    return {"status": "ok"}
