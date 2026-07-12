from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.engine.url import URL

from ingestion.config import DATABASE_CONFIG


def get_database_engine() -> Engine:
    missing_values = [
        key
        for key, value in DATABASE_CONFIG.items()
        if value is None
    ]

    if missing_values:
        raise ValueError(
            f"Missing database configuration values: {missing_values}"
        )

    connection_url = URL.create(
        drivername="postgresql+psycopg2",
        username=DATABASE_CONFIG["user"],
        password=DATABASE_CONFIG["password"],
        host=DATABASE_CONFIG["host"],
        port=DATABASE_CONFIG["port"],
        database=DATABASE_CONFIG["database"],
    )

    return create_engine(
        connection_url,
        pool_pre_ping=True,
    )