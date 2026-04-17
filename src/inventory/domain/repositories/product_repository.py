from abc import ABC, abstractmethod
from uuid import UUID

from inventory.domain.entities.product import Product


class ProductRepository(ABC):
    @abstractmethod
    async def get_all(self, catalog_id: UUID | None = None) -> list[Product]: ...

    @abstractmethod
    async def get_by_id(self, product_id: UUID) -> Product | None: ...

    @abstractmethod
    async def save(self, product: Product) -> Product: ...

    @abstractmethod
    async def delete(self, product_id: UUID) -> None: ...

    @abstractmethod
    async def assign_catalog(self, product_id: UUID, catalog_id: UUID) -> Product: ...

    @abstractmethod
    async def remove_catalog(self, product_id: UUID) -> Product: ...
