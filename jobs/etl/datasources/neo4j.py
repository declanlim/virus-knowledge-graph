import os
from typing import Optional, List, Dict, Any

from neo4j import GraphDatabase, Driver, Session, Record


class Neo4jConnection:
    """Neo4j database connection manager with proper type hints."""

    def __init__(self, uri: str, user: str, pwd: str) -> None:
        """
        Initialize Neo4j connection.

        Args:
            uri: Neo4j connection URI
            user: Database username
            pwd: Database password
        """
        self._uri: str = uri
        self._user: str = user
        self._pwd: str = pwd
        self._driver: Optional[Driver] = None
        try:
            self._driver = GraphDatabase.driver(self._uri, auth=(self._user, self._pwd))
        except Exception as e:
            print("Failed to create the driver:", e)

    def close(self) -> None:
        """Close the database connection."""
        if self._driver is not None:
            self._driver.close()

    def query(
        self,
        query: str,
        parameters: Optional[Dict[str, Any]] = None,
        db: Optional[str] = None
    ) -> List[Record]:
        """
        Execute a Cypher query and return results.

        Args:
            query: Cypher query string
            parameters: Query parameters
            db: Optional database name

        Returns:
            List of query result records
        """
        assert self._driver is not None, "Driver not initialized!"
        session: Optional[Session] = None
        response: Optional[List[Record]] = None
        try:
            session = (
                self._driver.session(database=db)
                if db is not None
                else self._driver.session()
            )
            response = list(session.run(query, parameters))
        except Exception as e:
            print("Query failed:", e)
        finally:
            if session is not None:
                session.close()
        return response if response is not None else []


def get_connection() -> Neo4jConnection:
    """
    Create and return a Neo4j connection using environment variables.

    Returns:
        Configured Neo4jConnection instance
    """
    return Neo4jConnection(
        uri=os.environ.get("NEO4J_URI", ""),
        user=os.environ.get("NEO4J_USER", ""),
        pwd=os.environ.get("NEO4J_PASSWORD", ""),
    )
