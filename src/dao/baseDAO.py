from src.dao.db import get_connection
from src.core.logger.logger import logger


class BaseDAO:

    def fetch_all(self, query: str, params=None):
        if params is None:
            params = ()

        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(query, params)
                    return cursor.fetchall()
        except Exception as error:
            logger.error(f"fetch_all error: {str(error)} | query={query}")
            raise

    def fetch_one(self, query: str, params=None):
        if params is None:
            params = ()

        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(query, params)
                    return cursor.fetchone()
        except Exception as error:
            logger.error(f"fetch_one error: {str(error)} | query={query}")
            raise

    def execute(self, query: str, params=None):
        if params is None:
            params = ()

        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(query, params)
                    connection.commit()
                    return True
        except Exception as error:
            logger.error(f"execute error: {str(error)} | query={query}")
            raise