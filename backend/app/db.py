"""Database access: one engine per app, configured from DATABASE_URL."""

import os

from sqlalchemy import Engine, create_engine, text

DEFAULT_DATABASE_URL = "postgresql+psycopg://carsharing:carsharing@localhost:5432/carsharing"


def database_url() -> str:
    return os.environ.get("DATABASE_URL", DEFAULT_DATABASE_URL)


def make_engine(url: str | None = None) -> Engine:
    return create_engine(url or database_url(), pool_pre_ping=True)


def ping(engine: Engine) -> bool:
    try:
        with engine.connect() as connection:
            connection.execute(text("select 1"))
        return True
    except Exception:
        return False
