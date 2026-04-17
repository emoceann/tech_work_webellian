from uuid import UUID, uuid4

from inventory.application.dtos.catalog_dto import CreateCatalogDTO, UpdateCatalogDTO
from inventory.domain.entities.catalog import Catalog
from inventory.domain.exceptions import NotFoundError
from inventory.domain.repositories.catalog_repository import CatalogRepository


class CatalogService:
    def __init__(self, repo: CatalogRepository) -> None:
        self._repo = repo

    async def list_catalogs(self) -> list[Catalog]:
        return await self._repo.get_all()

    async def get_catalog(self, catalog_id: UUID) -> Catalog:
        catalog = await self._repo.get_by_id(catalog_id)
        if catalog is None:
            raise NotFoundError("Catalog", catalog_id)
        return catalog

    async def create_catalog(self, dto: CreateCatalogDTO) -> Catalog:
        catalog = Catalog(id=uuid4(), name=dto.name, description=dto.description)
        return await self._repo.save(catalog)

    async def update_catalog(self, catalog_id: UUID, dto: UpdateCatalogDTO) -> Catalog:
        catalog = await self.get_catalog(catalog_id)
        if dto.name is not None:
            catalog.name = dto.name
        if dto.description is not None:
            catalog.description = dto.description
        return await self._repo.save(catalog)

    async def delete_catalog(self, catalog_id: UUID) -> None:
        await self.get_catalog(catalog_id)
        await self._repo.delete(catalog_id)
