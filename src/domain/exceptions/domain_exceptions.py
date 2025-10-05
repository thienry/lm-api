"""
Domain-specific exceptions for the application.
"""

class DomainException(Exception):
  """Base class for all domain-related exceptions."""
  pass


class ValidationError(DomainException):
  """Raised when a validation error occurs in the domain logic."""
  pass


class AliasValidationError(ValidationError):
  """Raised when an alias validation error occurs."""
  pass


class InvalidNameError(ValidationError):
  """Raised when a name is invalid."""
  pass


class InvalidDescriptionError(ValidationError):
  """Raised when a description is invalid."""
  pass


class InvalidModifierError(ValidationError):
  """Raised when a modifier is invalid."""
  pass
