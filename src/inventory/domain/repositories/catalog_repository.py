from abc import ABC, abstractmethod
from uuid import UUID

from inventory.domain.entities.catalog import Catalog


class CatalogRepository(ABC):
    @abstractmethod
    async def get_all(self) -> list[Catalog]: ...

    @abstractmethod
    async def get_by_id(self, catalog_id: UUID) -> Catalog | None: ...

    @abstractmethod
    async def save(self, catalog: Catalog) -> Catalog: ...

    @abstractmethod
    async def delete(self, catalog_id: UUID) -> None: ...
