from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from inventory.domain.entities.catalog import Catalog
from inventory.domain.repositories.catalog_repository import CatalogRepository
from inventory.infrastructure.mappers import catalog_mapper
from inventory.infrastructure.persistence.models.catalog_orm import CatalogORM


class SQLAlchemyCatalogRepository(CatalogRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_all(self) -> list[Catalog]:
        result = await self._session.execute(select(CatalogORM))
        return [catalog_mapper.orm_to_entity(row) for row in result.scalars().all()]

    async def get_by_id(self, catalog_id: UUID) -> Catalog | None:
        result = await self._session.get(CatalogORM, str(catalog_id))
        return catalog_mapper.orm_to_entity(result) if result else None

    async def save(self, catalog: Catalog) -> Catalog:
        existing = await self._session.get(CatalogORM, str(catalog.id))
        if existing:
            existing.name = catalog.name
            existing.description = catalog.description
            orm = existing
        else:
            orm = catalog_mapper.entity_to_orm(catalog)
            self._session.add(orm)
        await self._session.commit()
        await self._session.refresh(orm)
        return catalog_mapper.orm_to_entity(orm)

    async def delete(self, catalog_id: UUID) -> None:
        orm = await self._session.get(CatalogORM, str(catalog_id))
        if orm:
            await self._session.delete(orm)
            await self._session.commit()
