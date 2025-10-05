"""
Domain Repositories Package. Interfaces for data access and manipulation. This package contains
abstract base classes that define the contract for repository implementations.
"""

from src.domain.repositories.base_repository import IBaseRepository
from src.domain.repositories.alias_repository import IAliasRepository


__all__ = ["IBaseRepository", "IAliasRepository"]
