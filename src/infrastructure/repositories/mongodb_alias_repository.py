from datetime import datetime
from typing import List

from src.domain.entities.alias import Alias
from src.domain.exceptions.domain_exceptions import EntityNotFoundError, PersistenceError
from src.domain.repositories.alias_repository import IAliasRepository
from src.infrastructure.database.mongodb import MongoDB


class MongoDBAliasRepository(IAliasRepository):
  COLLECTION_NAME = 'aliases'

  def __init__(self) -> None:
    """
    Initializes the MongoDBAliasRepository by ensuring a connection to the database and setting up
    the collection for aliases.
    """
    self._collection = MongoDB.get_collection(self.COLLECTION_NAME)

  @staticmethod
  def _to_document(alias: Alias) -> dict:
    """
    Converts an Alias entity to a MongoDB document.

    Args:
      alias (Alias): The Alias entity to convert.

    Returns:
      dict: The corresponding MongoDB document.
    """
    return {
      'id': alias.id,
      'name': alias.name,
      'description': alias.description,
      'extra_info': alias.extra_info,
      'is_required': alias.is_required,
      'is_active': alias.is_active,
      'modified_by': alias.modified_by,
      'created_at': alias.created_at,
      'updated_at': alias.updated_at,
    }

  @staticmethod
  def _to_entity(document: dict) -> Alias:
    """
    Converts a MongoDB document to an Alias entity.

    Args:
      document (dict): The MongoDB document to convert.

    Returns:
      Alias: The corresponding Alias entity.
    """
    return Alias(
      id=document['_id'],
      name=document['name'],
      description=document['description'],
      extra_info=document.get('extra_info', ''),
      is_required=document.get('is_required', False),
      is_active=document.get('is_active', True),
      modified_by=document.get('modified_by'),
      created_at=document.get('created_at', datetime.utcnow()),
      updated_at=document.get('updated_at', datetime.utcnow()),
    )

  async def create(self, alias: Alias) -> None:
    """
    Creates a new alias in the database.

    Args:
      alias (Alias): The Alias entity to create.
    """
    try:
      document = self._to_document(alias)
      await self._collection.insert_one(document)
      return alias
    except Exception as e:
      raise PersistenceError(f'Failed to create alias: {alias.name} - {str(e)}')

  async def get_by_id(self, alias_id: str) -> Alias:
    """
    Retrieves an alias by its ID.

    Args:
      alias_id (str): The ID of the alias to retrieve.

    Returns:
      Alias: The retrieved Alias entity.

    Raises:
      EntityNotFoundError: If no alias with the given ID is found.
    """
    try:
      document = await self._collection.find_one({'_id': alias_id})
      return self._to_entity(document) if document else None
    except Exception as e:
      raise PersistenceError(f'Failed to get alias by id: {str(e)}')

  async def get_all(self, skip = 0, limit = 100) -> List[Alias]:
    """
    Retrieves all aliases with pagination. Defaults to 100 aliases if no limit is specified.

    Args:
      skip (int): The number of aliases to skip. Defaults to 0.
      limit (int): The maximum number of aliases to retrieve. Defaults to 100.
    
    Returns:
      List[Alias]: A list of retrieved Alias entities.
    """
    try:
      cursor = self._collection.find().skip(skip).limit(limit).sort('updated_at', -1)
      documents = await cursor.to_list(length=limit)
      return [self._to_entity(doc) for doc in documents]
    except Exception as e:
      raise PersistenceError(f'Failed to get all aliases: {str(e)}')
    
  async def update(self, alias: Alias) -> Alias:
    """
    Updates an existing alias in the database.

    Args:
      alias (Alias): The Alias entity to update.

    Returns:
      Alias: The updated Alias entity.

    Raises:
      EntityNotFoundError: If no alias with the given ID is found.
    """
    try:
      document = self._to_document(alias)
      result = await self._collection.replace_one({'_id': alias.id}, document)

      if result.matched_count == 0:
        raise EntityNotFoundError(alias.id, 'Alias')

      return alias
    except Exception as e:
      raise PersistenceError(f'Failed to update alias: {alias.id} - {str(e)}')

  async def delete(self, alias_id: str) -> bool:
    """
    Deletes an alias by its ID.

    Args:
      alias_id (str): The ID of the alias to delete.

    Returns:
      bool: True if the alias was deleted, False otherwise.

    Raises:
      EntityNotFoundError: If no alias with the given ID is found.
    """
    try:
      result = await self._collection.delete_one({'_id': alias_id})

      if result.deleted_count == 0:
        raise EntityNotFoundError(alias_id, 'Alias')

      return True
    except Exception as e:
      raise PersistenceError(f'Failed to delete alias: {alias_id} - {str(e)}')

  async def exists(self, alias_id: str) -> bool:
    """
    Checks if an alias exists by its ID.

    Args:
      alias_id (str): The ID of the alias to check.
    
    Returns:
      bool: True if the alias exists, False otherwise.
    """
    try:
      count = await self._collection.count_documents({'_id': alias_id}, limit=1)
      return count > 0
    except Exception as e:
      raise PersistenceError(f'Failed to check existence of alias: {alias_id} - {str(e)}')

  async def count(self) -> int:
    """
    Counts the total number of aliases.

    Returns:
      int: The total number of aliases.

    Raises:
      PersistenceError: If the count operation fails.
    """
    try:
      return await self._collection.count_documents({})
    except Exception as e:
        raise PersistenceError(f'Failed to count aliases: {str(e)}')

  async def find_by_name(self, name: str) -> List[Alias]:
    """
    Finds aliases by name.

    Args:
      name (str): The name to search for.

    Returns:
      List[Alias]: A list of Alias entities matching the name.

    Raises:
      PersistenceError: If the find operation fails.
    """
    try:
      cursor = self._collection.find({
        'name': {'$regex': name, '$options': 'i'},
        'is_active': True
      }).sort('name', 1)
      documents = await cursor.to_list(length=100)
      return [self._to_entity(doc) for doc in documents]
            
    except Exception as e:
      raise PersistenceError(f'Failed to find by name: {str(e)}')
    
  async def find_by_modifier(self, modified_by: str) -> List[Alias]:
    """
    Finds aliases by the modifier's identifier.

    Args:
      modified_by (str): The identifier of the user who modified the aliases.

    Returns:
      List[Alias]: A list of Alias entities modified by the specified user.

    Raises:
      PersistenceError: If the find operation fails.
    """
    try:
      cursor = self._collection.find({
        'modified_by': {'$regex': modified_by, '$options': 'i'}
      }).sort('updated_at', -1)
      documents = await cursor.to_list(length=100)
      return [self._to_entity(doc) for doc in documents]

    except Exception as e:
      raise PersistenceError(f'Failed to find by modifier: {str(e)}')
  
  async def find_active(self, skip: int = 0, limit: int = 100) -> List[Alias]:
    """
    Finds active aliases.

    Args:
      skip (int): The number of documents to skip.
      limit (int): The maximum number of documents to return.

    Returns:
      List[Alias]: A list of active Alias entities.

    Raises:
      PersistenceError: If the find operation fails.
    """
    try:
      cursor = self._collection.find({
        'is_active': True
      }).skip(skip).limit(limit).sort('updated_at', -1)
      documents = await cursor.to_list(length=limit)
      return [self._to_entity(doc) for doc in documents]

    except Exception as e:
      raise PersistenceError(f'Failed to find active: {str(e)}')
  
  async def find_inactive(self, skip: int = 0, limit: int = 100) -> List[Alias]:
    """
    Finds inactive aliases.

    Args:
      skip (int): The number of documents to skip.
      limit (int): The maximum number of documents to return.

    Returns:
      List[Alias]: A list of inactive Alias entities.

    Raises:
      PersistenceError: If the find operation fails.
    """
    try:
      cursor = self._collection.find({
        'is_active': False
      }).skip(skip).limit(limit).sort('updated_at', -1)
      documents = await cursor.to_list(length=limit)
      return [self._to_entity(doc) for doc in documents]

    except Exception as e:
      raise PersistenceError(f'Failed to find inactive: {str(e)}')
  
  async def search(self, query: str, skip: int = 0, limit: int = 100) -> List[Alias]:
    """
    Searches aliases by name or description.

    Args:
      query (str): The search query.
      skip (int): The number of documents to skip.
      limit (int): The maximum number of documents to return.

    Returns:
      List[Alias]: A list of Alias entities matching the search query.

    Raises:
      PersistenceError: If the search operation fails.
    """
    try:
      cursor = self._collection.find({
        '$or': [
          {'name': {'$regex': query, '$options': 'i'}},
          {'description': {'$regex': query, '$options': 'i'}},
        ],
        'is_active': True
      }).skip(skip).limit(limit)
      documents = await cursor.to_list(length=limit)
      return [self._to_entity(doc) for doc in documents]

    except Exception as e:
      raise PersistenceError(f'Failed to search: {str(e)}')
  
  async def count_active(self) -> int:
    """
    Counts the number of active aliases.

    Returns:
      int: The number of active aliases.

    Raises:
      PersistenceError: If the count operation fails.
    """
    try:
      return await self._collection.count_documents({'is_active': True})
    except Exception as e:
      raise PersistenceError(f'Failed to count active: {str(e)}')
  
  async def count_inactive(self) -> int:
    """
    Counts the number of inactive aliases.

    Returns:
      int: The number of inactive aliases.

    Raises:
      PersistenceError: If the count operation fails.
    """
    try:
      return await self._collection.count_documents({'is_active': False})
    except Exception as e:
      raise PersistenceError(f'Failed to count inactive: {str(e)}')
  
  async def bulk_create(self, aliases: List[Alias]) -> List[Alias]:
    """
    Creates multiple aliases in bulk.

    Args:
      aliases (List[Alias]): A list of Alias entities to create.

    Returns:
      List[Alias]: The list of created Alias entities.
    
    Raises:
      PersistenceError: If the bulk create operation fails.
    """
    try:
      if not aliases:
        return []

      documents = [self._to_document(alias) for alias in aliases]
      await self._collection.insert_many(documents, ordered=False)
      return aliases

    except Exception as e:
      raise PersistenceError(f'Failed to bulk create: {str(e)}')
  
  async def get_recent(self, limit: int = 10) -> List[Alias]:
    """
    Retrieves the most recently updated aliases.

    Args:
      limit (int): The maximum number of recent aliases to retrieve.

    Returns:
      List[Alias]: A list of the most recently updated Alias entities.

    Raises:
      PersistenceError: If the retrieval operation fails.
    """
    try:
      cursor = self._collection.find().sort('updated_at', -1).limit(limit)
      documents = await cursor.to_list(length=limit)
      return [self._to_entity(doc) for doc in documents]
          
    except Exception as e:
      raise PersistenceError(f'Failed to get recent: {str(e)}')
