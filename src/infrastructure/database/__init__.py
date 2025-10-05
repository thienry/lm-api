"""
Infrastructure package initialization. This package contains modules related to infrastructure
components such as databases, caches, and external services. This package is designed to provide a
clean interface for interacting with various infrastructure components, ensuring that the rest of
the application remains decoupled from specific implementations. It promotes modularity and
maintainability by encapsulating infrastructure-related logic within dedicated modules.
"""

from src.infrastructure.database.mongodb import MongoDB


__all__ = ['MongoDB']
