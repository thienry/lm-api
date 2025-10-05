"""
MongoDB connection management using Motor (asynchronous MongoDB driver). This module provides a
class to manage the connection to a MongoDB database, including methods to connect, disconnect, and
retrieve collections. It also includes error handling and logging.
"""

import logging
from typing import Optional

from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase, AsyncIOMotorCollection


logger = logging.getLogger(__name__)


class MongoDB:
  """
  MongoDB connection manager using Motor. This class provides methods to connect to a MongoDB
  database, disconnect, retrieve the database and collections, and perform health checks. It ensures
  that only one connection is active at a time and handles connection errors gracefully.

  Attributes:
    _client (Optional[AsyncIOMotorClient]): The MongoDB client instance.
    _database (Optional[AsyncIOMotorDatabase]): The connected MongoDB database instance.
    _database_name (Optional[str]): The name of the connected database.

  Methods:
    connect(uri: str, database_name: str) -> None: Connect to the MongoDB database.
    disconnect() -> None: Disconnect from the MongoDB database.
    get_database() -> AsyncIOMotorDatabase: Get the connected MongoDB database instance.
    get_collection(collection_name: str) -> AsyncIOMotorCollection: Get a collection from the database.
    health_check() -> bool: Perform a health check on the MongoDB connection.

  Raises:
    ConnectionError: If the connection to MongoDB fails.
    RuntimeError: If attempting to access the database or collections when not connected.
  """

  _client: Optional[AsyncIOMotorClient] = None
  _database: Optional[AsyncIOMotorDatabase] = None
  _database_name: Optional[str] = None

  @classmethod
  async def connect(cls, uri: str, database_name: str) -> None:
    """
    Connect to the MongoDB database. If the connection fails, it raises a ConnectionError.

    Args:
      uri (str): The MongoDB connection URI.
      database_name (str): The name of the database to connect to.
    
    Raises:
      ConnectionError: If the connection to MongoDB fails.
    """
    if cls._client is None:
      try:
        logger.info(f'Connecting to MongoDB: {uri}')

        cls._client = AsyncIOMotorClient(
          uri, maxPoolSize=50, minPoolSize=10, maxIdleTimeMS=30000, serverSelectionTimeoutMS=5000)

        cls._database_name = database_name
        cls._database = cls._client[database_name]

        await cls._client.admin.command('ping')

        logger.info(f'Connected to MongoDB database: {database_name}')
      except Exception as e:
        logger.error(f'Failed to connect to MongoDB: {str(e)}')
        cls._client = None
        cls._database = None
        raise ConnectionError(f'Could not connect to MongoDB: {str(e)}')

  @classmethod
  async def disconnect(cls) -> None:
    """
    Disconnect from the MongoDB database.
    """
    if cls._client is not None:
      logger.info('Disconnecting from MongoDB')
      cls._client.close()
      cls._client = None
      cls._database = None
      cls._database_name = None
      logger.info('Disconnected from MongoDB')

  @classmethod
  def get_database(cls) -> AsyncIOMotorDatabase:
    """
    Get the connected MongoDB database instance.

    Returns:
      AsyncIOMotorDatabase: The connected MongoDB database instance.

    Raises:
      RuntimeError: If the database is not connected.
    """
    if cls._database is None:
      raise RuntimeError('MongoDB not connected. Call MongoDB.connect() first.')
    return cls._database

  @classmethod
  def get_collection(cls, collection_name: str) -> AsyncIOMotorCollection:
    """
    Get a collection from the connected MongoDB database.

    Args:
      collection_name (str): The name of the collection to retrieve.

    Returns:
      AsyncIOMotorCollection: The requested MongoDB collection.

    Raises:
      RuntimeError: If the database is not connected.
    """
    db = cls.get_database()
    return db[collection_name]

  @classmethod
  async def health_check(cls) -> bool:
    """
    Performs a health check on the MongoDB connection.

    Returns:
      bool: True if the connection is healthy, False otherwise.
    """
    try:
      if cls._client is None:
        return False

      await cls._client.admin.command('ping')

      return True
    except Exception as e:
      logger.error(f'MongoDB health check failed: {str(e)}')
      return False

