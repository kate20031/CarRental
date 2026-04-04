import psycopg
from psycopg.rows import dict_row

from config.dbConfig import DB_CONFIG
from src.core.logger.logger import logger


def get_connection():
    try:
        connection = psycopg.connect(
            host=DB_CONFIG["host"],
            port=DB_CONFIG["port"],
            dbname=DB_CONFIG["dbname"],
            user=DB_CONFIG["user"],
            password=DB_CONFIG["password"],
            row_factory=dict_row
        )
        return connection
    except Exception as error:
        logger.error(f"Database connection error: {str(error)}")
        raise