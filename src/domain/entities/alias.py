from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

from src.domain.exceptions.alias_exceptions import (
  InvalidNameError,
  InvalidDescriptionError,
  InvalidModifierError
)


@dataclass
class Alias:
  """
  Represents an alias with a name, description, and other metadata.
  Attributes:
    id (str): Unique identifier for the alias.
    name (str): Name of the alias.
    description (str): Description of the alias.
    modified_by (str): User who last modified the alias.
    is_required (bool): Indicates if the alias is required.
    extra_info (Optional[str]): Additional information about the alias.
    created_at (datetime): Timestamp when the alias was created.
    updated_at (datetime): Timestamp when the alias was last updated.
    is_active (bool): Indicates if the alias is active.
  """
  name: str
  description: str
  modified_by: str
  is_required: bool = False
  extra_info: Optional[str] = None

  # Auto-generated fields
  id: str = field(default_factory=lambda: str( datetime.utcnow().timestamp()).replace('.', ''))
  created_at: datetime = field(default_factory=datetime.utcnow)
  updated_at: datetime = field(default_factory=datetime.utcnow)
  is_active: bool = True

  # Validation constraints
  MIN_NAME_LENGTH: int = 2
  MIN_MODIFIER_LENGTH: int = 2
  MIN_DESCRIPTION_LENGTH: int = 5
  MAX_NAME_LENGTH: int = 100
  MAX_EXTRA_INFO_LENGTH: int = 1000
  MAX_DESCRIPTION_LENGTH: int = 500

  def __post_init__(self) -> None:
    """
    Post-initialization processing. Validates the alias attributes.
    """
    self.validate()

  def validate(self) -> None:
    """
    Validates the alias attributes according to defined constraints. Raises appropriate exceptions
    if validation fails.
    """
    # Validate name
    if not self.name or not self.name.strip():
      raise InvalidNameError("Alias name cannot be empty.")
    if len(self.name.strip()) < self.MIN_NAME_LENGTH:
      raise InvalidNameError(f"Alias name must be at least {self.MIN_NAME_LENGTH} characters long.")
    if len(self.name) > self.MAX_NAME_LENGTH:
      raise InvalidNameError(f"Alias name cannot exceed {self.MAX_NAME_LENGTH} characters.")

    # Validate description
    if not self.description or not self.description.strip():
      raise InvalidDescriptionError("Alias description cannot be empty.")
    if len(self.description.strip()) < self.MIN_DESCRIPTION_LENGTH:
      raise InvalidDescriptionError(f"Alias description must be at least {self.MIN_DESCRIPTION_LENGTH} characters long.")
    if len(self.description) > self.MAX_DESCRIPTION_LENGTH:
      raise InvalidDescriptionError(f"Alias description cannot exceed {self.MAX_DESCRIPTION_LENGTH} characters.")

    # Validate modifier
    if not self.modified_by or not self.modified_by.strip():
      raise InvalidModifierError("Modifier cannot be empty.")
    if len(self.modified_by.strip()) < self.MIN_MODIFIER_LENGTH:
      raise InvalidModifierError(f"Modifier must be at least {self.MIN_MODIFIER_LENGTH} characters long.")

    # Validate extra_info   
    if self.extra_info is None:
      self.extra_info = ""
    elif len(self.extra_info) > self.MAX_EXTRA_INFO_LENGTH:
      raise InvalidDescriptionError(f"Extra info cannot exceed {self.MAX_EXTRA_INFO_LENGTH} characters.")

    # Trim whitespace
    self.name = self.name.strip()
    self.description = self.description.strip()
    self.modified_by = self.modified_by.strip()

  def update_info(
    self, name: Optional[str] = None, description: Optional[str] = None,
    extra_info: Optional[str] = None, modified_by: Optional[str] = None) -> None:
    """
    Updates the alias information. Only non-None parameters will be updated.

    Args:
      name (Optional[str]): New name for the alias.
      description (Optional[str]): New description for the alias.
      extra_info (Optional[str]): New extra information for the alias.
      modified_by (Optional[str]): User who modified the alias.
    
    Raises:
      InvalidNameError: If the new name is invalid.
      InvalidDescriptionError: If the new description is invalid.
      InvalidModifierError: If the new modifier is invalid.
    """
    if name is not None:
      self.name = name
    if description is not None:
      self.description = description
    if extra_info is not None:
      self.extra_info = extra_info
    if modified_by is not None:
      self.modified_by = modified_by

    self.updated_at = datetime.utcnow()
    self.validate()
  
  def change_modifier(self, new_modifier: str) -> None:
    """
    Updates the modifier for the alias.

    Args:
      new_modifier (str): The new modifier for the alias.

    Raises:
      InvalidModifierError: If the new modifier is invalid.
    """
    if not new_modifier or not len(new_modifier.strip()) >= self.MIN_MODIFIER_LENGTH:
      raise InvalidModifierError(f"Modifier must be at least {self.MIN_MODIFIER_LENGTH} characters long.")
    self.modified_by = new_modifier.strip()
    self.updated_at = datetime.utcnow()

  def activate(self) -> None:
    """
    Activates the alias.
    """
    self.is_active = True
    self.updated_at = datetime.utcnow()

  def deactivate(self) -> None:
    """
    Deactivates the alias.
    """
    self.is_active = False
    self.updated_at = datetime.utcnow()

  def __repr__(self):
    """
    Returns a string representation of the alias.
    """
    return (f"Alias(id={self.id!r}, name={self.name!r}, is_active={self.is_active!r})")

  def __str__(self):
    """
    Returns a user-friendly string representation of the alias.
    """
    return f"{self.name} - {self.description[:50]}..."
