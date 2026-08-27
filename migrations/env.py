from sqlalchemy import engine_from_config, pool

from alembic import context

from App.config import settings
from Data.storage.database import Base

# Import all database models so SQLAlchemy registers
# their tables in Base.metadata.
from Data.storage.models import (
    Security,
    Fundamental,
    Quote,
    HistoricalPrice,
)


# Alembic configuration object
config = context.config


# Build the PostgreSQL connection URL from .env settings
DATABASE_URL = (
    f"postgresql+psycopg2://"
    f"{settings.database_user}:"
    f"{settings.database_password}@"
    f"{settings.database_host}:"
    f"{settings.database_port}/"
    f"{settings.database_name}"
)


# Give Alembic the database connection information
config.set_main_option(
    "sqlalchemy.url",
    DATABASE_URL,
)


# Tell Alembic about our SQLAlchemy models
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """
    Run migrations without creating a database connection.
    """

    url = config.get_main_option("sqlalchemy.url")

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={
            "paramstyle": "named"
        },
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """
    Run migrations while connected to PostgreSQL.
    """

    connectable = engine_from_config(
        config.get_section(
            config.config_ini_section,
            {}
        ),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:

        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )

        with context.begin_transaction():
            context.run_migrations()


# Choose offline or online migration mode
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()