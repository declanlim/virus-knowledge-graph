import os
from typing import Any

import psycopg2
from psycopg2.extensions import connection


def get_serratus_connection() -> connection:
    """
    Get connection to Serratus public database.

    These credentials are public:
    https://github.com/ababaian/serratus/wiki/SQL-Schema

    Returns:
        PostgreSQL database connection
    """
    return psycopg2.connect(
        database="summary",
        host="serratus-aurora-20210406.cluster-ro-ccz9y6yshbls.us-east-1.rds.amazonaws.com",
        user="public_reader",
        password="serratus",
        port="5432",
    )


def get_logan_connection() -> connection:
    """
    Get read-only connection to Logan database.

    Returns:
        PostgreSQL database connection
    """
    return psycopg2.connect(
        database=os.environ.get('PG_DATABASE_LOGAN', ''),
        host=os.environ.get('PG_HOST_LOGAN', ''),
        user=os.environ.get('PG_USER_LOGAN', ''),
        password=os.environ.get('PG_PASSWORD_LOGAN', ''),
        port="5432")


def get_logan_write_connection() -> connection:
    """
    Get write connection to Logan database.

    Returns:
        PostgreSQL database connection
    """
    return psycopg2.connect(
        database=os.environ.get('PG_DATABASE_LOGAN', ''),
        host=os.environ.get('PG_HOST_LOGAN', ''),
        user=os.environ.get('PG_WRITE_USER_LOGAN', ''),
        password=os.environ.get('PG_WRITE_PASSWORD_LOGAN', ''),
        port="5432")

