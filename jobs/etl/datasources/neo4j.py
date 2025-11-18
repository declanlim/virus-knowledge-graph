import os

from neo4j import GraphDatabase


class Neo4jConnection:
    def __init__(self, uri, user, pwd):
        self._uri = uri
        self._user = user
        self._pwd = pwd
        self._driver = None
        try:
            self._driver = GraphDatabase.driver(self._uri, auth=(self._user, self._pwd))
        except Exception as e:
            print("Failed to create the driver:", e)

    def __enter__(self):
        """Context manager entry."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit - ensures driver is closed."""
        self.close()
        return False

    def close(self):
        if self._driver is not None:
            self._driver.close()

    def query(self, query, parameters=None, db=None):
        """
        Execute a Cypher query using context manager for automatic session cleanup.
        """
        assert self._driver is not None, "Driver not initialized!"

        # Use context manager for automatic session cleanup
        with self._driver.session(database=db) if db else self._driver.session() as session:
            try:
                response = list(session.run(query, parameters))
                return response
            except Exception as e:
                print("Query failed:", e)
                raise


def get_connection():
    return Neo4jConnection(
        uri=os.environ.get("NEO4J_URI"),
        user=os.environ.get("NEO4J_USER"),
        pwd=os.environ.get("NEO4J_PASSWORD"),
    )
