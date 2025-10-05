"""
Alias-related exceptions. These exceptions inherit from domain-specific exceptions. This module
depends on domain_exceptions.py for base exception classes.
"""

from src.domain.exceptions.domain_exceptions import ValidationError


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
