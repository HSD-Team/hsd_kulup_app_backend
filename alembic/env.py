"""Alembic migration'ları çalıştırırken bu dosyayı kullanır."""

from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

from app.core.config import settings
from app.models import Base
from app.models.base import UTCDateTime

config = context.config

# Veritabanı adresi uygulamanın ayarlarından (.env) gelir. "%" işareti ini dosyası
# kuralı gereği "%%" olarak yazılır.
config.set_main_option("sqlalchemy.url", settings.database_url.replace("%", "%%"))

if config.config_file_name is not None:
    fileConfig(config.config_file_name, disable_existing_loggers=False)

# --autogenerate modelleri bu metadata ile karşılaştırıp farkı migration'a yazar.
target_metadata = Base.metadata


def render_item(type_, obj, autogen_context):
    """UTCDateTime yalnızca Python tarafında çalışır; migration'a düz DateTime yazılır."""
    if type_ == "type" and isinstance(obj, UTCDateTime):
        return "sa.DateTime(timezone=True)"
    return False


def run_migrations_offline() -> None:
    context.configure(
        url=config.get_main_option("sqlalchemy.url"),
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        render_as_batch=True,
        render_item=render_item,
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        # render_as_batch: SQLite ALTER TABLE'ı az destekler. Bu ayarla Alembic
        # sütun değişikliklerinde tabloyu kopyalayıp yeniden kurar.
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            render_as_batch=True,
            render_item=render_item,
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
