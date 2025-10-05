"""
Base repository interface. Defines the contract for generic data operations. This interface can be
extended by specific entity repositories to include additional methods.
"""

from abc import ABC, abstractmethod
from typing import Generic, TypeVar, List, Optional

T = TypeVar('T')


class IBaseRepository(ABC, Generic[T]):
  """
  Base repository interface for CRUD operations.
  """
  @abstractmethod
  async def create(self, entity: T) -> T:
    """
    Create a new entity in the repository.

    Args:
      entity (T): The entity to create.

    Returns:
      T: The created entity.  
    """
    pass

  @abstractmethod
  async def get_by_id(self, entity_id: str) -> Optional[T]:
    """
    Get an entity by its ID.

    Args:
      entity_id (str): The ID of the entity to retrieve.

    Returns:
      Optional[T]: The retrieved entity, or None if not found.
    """
    pass

  @abstractmethod
  async def get_all(self, skip: int = 0, limit: int = 100) -> List[T]:
    """
    Get all entities from the repository.

    Args:
      skip (int): Number of entities to skip.
      limit (int): Maximum number of entities to return.

    Returns:
      List[T]: A list of entities.
    """
    pass

  @abstractmethod
  async def delete(self, entity_id: str) -> bool:
    """
    Delete an entity by its ID.

    Args:
      entity_id (str): The ID of the entity to delete.

    Returns:
      bool: True if the entity was deleted, False otherwise.
    """
    pass

  @abstractmethod
  async def exists(self, entity_id: str) -> bool:
    """
    Check if an entity exists by its ID.

    Args:
      entity_id (str): The ID of the entity to check.

    Returns:
      bool: True if the entity exists, False otherwise.
    """
    pass

  @abstractmethod
  async def count(self) -> int:
    """
    Get the total number of entities in the repository.

    Returns:
      int: The total number of entities.
    """
    pass
