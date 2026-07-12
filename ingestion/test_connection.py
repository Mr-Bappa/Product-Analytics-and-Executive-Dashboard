from sqlalchemy import text

from ingestion.database import get_database_engine


def test_connection() -> None:
    engine = get_database_engine()

    try:
        with engine.connect() as connection:
            result = connection.execute(
                text(
                    """
                    SELECT
                        current_database() AS database_name,
                        current_user AS database_user
                    """
                )
            ).mappings().one()

            print("Database connection successful")
            print(f"Database: {result['database_name']}")
            print(f"User: {result['database_user']}")

    except Exception as exc:
        print(f"Database connection failed: {exc}")
        raise

    finally:
        engine.dispose()


if __name__ == "__main__":
    test_connection()