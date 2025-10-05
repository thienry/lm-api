"""
Alias repository interface. Defines the contract for alias-specific data operations. Extends the
base repository interface.
"""

from abc import abstractmethod
from typing import List

from src.domain.entities.alias import Alias
from src.domain.repositories.base_repository import IBaseRepository


class IAliasRepository(IBaseRepository[Alias]):
  @abstractmethod
  async def find_by_name(self, name: str) -> List[Alias]:
    """
    Find an alias by its name.

    Args:
      name (str): The name of the alias to find.

    Returns:
      List[Alias]: The found alias, or an empty list if not found.
    """
    pass

  @abstractmethod
  async def find_by_modifier(self, modified_by: str) -> List[Alias]:
    """
    Find aliases by the modifier's name.

    Args:
      modifier (str): The name of the modifier to search for.

    Returns:
      List[Alias]: A list of aliases modified by the given modifier.
    """
    pass

  @abstractmethod
  async def find_active(self, skip: int = 0, limit: int = 100) -> List[Alias]:
    """
    Find all active aliases.

    Args:
      skip (int): Number of aliases to skip.
      limit (int): Maximum number of aliases to return.

    Returns:
      List[Alias]: A list of active aliases.
    """
    pass

  @abstractmethod
  async def find_inactive(self, skip: int = 0, limit: int = 100) -> List[Alias]:
    """
    Find all inactive aliases.

    Args:
      skip (int): Number of aliases to skip.
      limit (int): Maximum number of aliases to return.

    Returns:
      List[Alias]: A list of inactive aliases.
    """
    pass

  @abstractmethod
  async def find_inactive(self, skip: int = 0, limit: int = 100) -> List[Alias]:
    """
    Find all inactive aliases.

    Args:
      skip (int): Number of aliases to skip.
      limit (int): Maximum number of aliases to return.

    Returns:
      List[Alias]: A list of inactive aliases.
    """
    pass
    
  @abstractmethod
  async def search(self, query: str, skip: int = 0, limit: int = 100) -> List[Alias]:
    """
    Search for aliases matching the query.

    Args:
      query (str): The search query.
      skip (int): Number of aliases to skip.
      limit (int): Maximum number of aliases to return.

    Returns:
      List[Alias]: A list of matching aliases.
    """
    pass
    
  @abstractmethod
  async def count_active(self) -> int:
    """
    Count all active aliases.

    Returns:
      int: The number of active aliases.
    """
    pass

  @abstractmethod
  async def count_inactive(self) -> int:
    """
    Count all inactive aliases.

    Returns:
      int: The number of inactive aliases.
    """
    pass

  @abstractmethod
  async def bulk_create(self, aliases: List[Alias]) -> List[Alias]:
    """
    Create multiple aliases in the repository.
    
    Args:
      aliases (List[Alias]): The list of aliases to create.
    
    Returns:
      List[Alias]: The created aliases.
    """
    pass
    
  @abstractmethod
  async def get_recent(self, limit: int = 10) -> List[Alias]:
    """
    Get the most recently created aliases.

    Args:
      limit (int): Maximum number of recent aliases to return.

    Returns:
      List[Alias]: A list of the most recently created aliases.
    """
    pass

