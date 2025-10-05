"""
Domain-specific exceptions for the application.
"""

class DomainException(Exception):
  """Base class for all domain-related exceptions."""
  pass


class ValidationError(DomainException):
  """Raised when a validation error occurs in the domain logic."""
  pass


class PersistenceError(DomainException):
  """Raised when a persistence error occurs."""
  pass


class EntityNotFoundError(PersistenceError):
  """Raised when an entity is not found in the persistence layer."""
  def __init__(self, entity_id: str, entity_type: str = 'Entity') -> None:
    self.entity_id = entity_id
    self.entity_type = entity_type
    super().__init__(f'{entity_type} with ID "{entity_id}" not found.')


class DuplicateEntityError(PersistenceError):
  """Raised when a duplicate entity is found in the persistence layer."""
  def __init__(self, entity_id: str, entity_type: str = 'Entity') -> None:
    self.entity_id = entity_id
    self.entity_type = entity_type
    super().__init__(f'Duplicate {entity_type} with ID "{entity_id}" already exists.')
