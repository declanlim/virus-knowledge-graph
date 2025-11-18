import os
import logging

import psycopg2
from psycopg2 import OperationalError, DatabaseError

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def get_serratus_connection():
    """
    Get connection to Serratus public database.
    These credentials are public:
    https://github.com/ababaian/serratus/wiki/SQL-Schema
    """
    try:
        conn = psycopg2.connect(
            database="summary",
            host="serratus-aurora-20210406.cluster-ro-ccz9y6yshbls.us-east-1.rds.amazonaws.com",
            user="public_reader",
            password="serratus",
            port="5432",
        )
        logger.info("Successfully connected to Serratus database")
        return conn
    except OperationalError as e:
        logger.error(f"Failed to connect to Serratus database: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error connecting to Serratus database: {e}")
        raise


def get_logan_connection():
    """Get read-only connection to Logan database."""
    try:
        required_vars = ['PG_DATABASE_LOGAN', 'PG_HOST_LOGAN', 'PG_USER_LOGAN', 'PG_PASSWORD_LOGAN']
        missing_vars = [var for var in required_vars if not os.environ.get(var)]
        if missing_vars:
            raise ValueError(f"Missing required environment variables: {', '.join(missing_vars)}")

        conn = psycopg2.connect(
            database=os.environ.get('PG_DATABASE_LOGAN'),
            host=os.environ.get('PG_HOST_LOGAN'),
            user=os.environ.get('PG_USER_LOGAN'),
            password=os.environ.get('PG_PASSWORD_LOGAN'),
            port="5432"
        )
        logger.info("Successfully connected to Logan database (read-only)")
        return conn
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        raise
    except OperationalError as e:
        logger.error(f"Failed to connect to Logan database: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error connecting to Logan database: {e}")
        raise


def get_logan_write_connection():
    """Get write connection to Logan database."""
    try:
        required_vars = ['PG_DATABASE_LOGAN', 'PG_HOST_LOGAN', 'PG_WRITE_USER_LOGAN', 'PG_WRITE_PASSWORD_LOGAN']
        missing_vars = [var for var in required_vars if not os.environ.get(var)]
        if missing_vars:
            raise ValueError(f"Missing required environment variables: {', '.join(missing_vars)}")

        conn = psycopg2.connect(
            database=os.environ.get('PG_DATABASE_LOGAN'),
            host=os.environ.get('PG_HOST_LOGAN'),
            user=os.environ.get('PG_WRITE_USER_LOGAN'),
            password=os.environ.get('PG_WRITE_PASSWORD_LOGAN'),
            port="5432"
        )
        logger.info("Successfully connected to Logan database (write)")
        return conn
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        raise
    except OperationalError as e:
        logger.error(f"Failed to connect to Logan database (write): {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error connecting to Logan database (write): {e}")
        raise

