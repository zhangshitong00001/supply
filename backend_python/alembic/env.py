# =============================================================================
# Chuanliang Supply Chain System — Alembic Migration Environment
# =============================================================================

from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool

from alembic import context

# Alembic Config object
config = context.config

# Set up Python logging from alembic.ini
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Import all models so Alembic can detect them for autogenerate
from app.shared.base_model import Base
# Import domain models (registered on Base.metadata)
import app.auth.models       # noqa: F401
import app.customer.models   # noqa: F401
import app.inquiry.models    # noqa: F401
import app.operation.models  # noqa: F401
import app.finance.models    # noqa: F401
import app.notification.models  # noqa: F401
import app.integration.models   # noqa: F401

target_metadata = Base.metadata


def get_url() -> str:
    """Get the database URL from settings (sync driver for Alembic)."""
    from app.config import settings
    return settings.sync_database_url


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode (emit SQL without connecting to DB)."""
    url = get_url()
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""
    configuration = config.get_section(config.config_ini_section, {})
    configuration["sqlalchemy.url"] = get_url()
    connectable = engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()
    connectable.dispose()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
