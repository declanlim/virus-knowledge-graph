import os
import logging

from neo4j import GraphDatabase
from neo4j.exceptions import ServiceUnavailable, AuthError, Neo4jError

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class Neo4jConnection:
    def __init__(self, uri, user, pwd):
        self._uri = uri
        self._user = user
        self._pwd = pwd
        self._driver = None
        try:
            self._driver = GraphDatabase.driver(self._uri, auth=(self._user, self._pwd))
            logger.info(f"Successfully connected to Neo4j at {self._uri}")
        except AuthError as e:
            logger.error(f"Authentication failed for Neo4j at {self._uri}: {e}")
            raise
        except ServiceUnavailable as e:
            logger.error(f"Neo4j service unavailable at {self._uri}: {e}")
            raise
        except Exception as e:
            logger.error(f"Failed to create Neo4j driver: {e}")
            raise

    def close(self):
        if self._driver is not None:
            try:
                self._driver.close()
                logger.info("Neo4j connection closed successfully")
            except Exception as e:
                logger.error(f"Error closing Neo4j connection: {e}")
                raise

    def query(self, query, parameters=None, db=None):
        if self._driver is None:
            raise RuntimeError("Driver not initialized!")

        session = None
        response = None
        try:
            session = (
                self._driver.session(database=db)
                if db is not None
                else self._driver.session()
            )
            response = list(session.run(query, parameters))
            logger.debug(f"Query executed successfully, returned {len(response)} records")
        except Neo4jError as e:
            logger.error(f"Neo4j query failed: {e}\nQuery: {query[:200]}...")
            raise
        except Exception as e:
            logger.error(f"Unexpected error during query execution: {e}")
            raise
        finally:
            if session is not None:
                try:
                    session.close()
                except Exception as e:
                    logger.warning(f"Error closing session: {e}")
        return response


def get_connection():
    return Neo4jConnection(
        uri=os.environ.get("NEO4J_URI"),
        user=os.environ.get("NEO4J_USER"),
        pwd=os.environ.get("NEO4J_PASSWORD"),
    )
