from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from inventory.domain.entities.product import Product
from inventory.domain.repositories.product_repository import ProductRepository
from inventory.infrastructure.mappers import product_mapper
from inventory.infrastructure.persistence.models.product_orm import ProductORM


class SQLAlchemyProductRepository(ProductRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_all(self, catalog_id: UUID | None = None) -> list[Product]:
        stmt = select(ProductORM)
        if catalog_id is not None:
            stmt = stmt.where(ProductORM.catalog_id == str(catalog_id))
        result = await self._session.execute(stmt)
        return [product_mapper.orm_to_entity(row) for row in result.scalars().all()]

    async def get_by_id(self, product_id: UUID) -> Product | None:
        result = await self._session.get(ProductORM, str(product_id))
        return product_mapper.orm_to_entity(result) if result else None

    async def save(self, product: Product) -> Product:
        existing = await self._session.get(ProductORM, str(product.id))
        if existing:
            existing.name = product.name
            existing.description = product.description
            existing.price = float(product.price)
            existing.catalog_id = str(product.catalog_id) if product.catalog_id else None
            orm = existing
        else:
            orm = product_mapper.entity_to_orm(product)
            self._session.add(orm)
        await self._session.commit()
        await self._session.refresh(orm)
        return product_mapper.orm_to_entity(orm)

    async def delete(self, product_id: UUID) -> None:
        orm = await self._session.get(ProductORM, str(product_id))
        if orm:
            await self._session.delete(orm)
            await self._session.commit()

    async def assign_catalog(self, product_id: UUID, catalog_id: UUID) -> Product:
        orm = await self._session.get(ProductORM, str(product_id))
        orm.catalog_id = str(catalog_id)
        await self._session.commit()
        await self._session.refresh(orm)
        return product_mapper.orm_to_entity(orm)

    async def remove_catalog(self, product_id: UUID) -> Product:
        orm = await self._session.get(ProductORM, str(product_id))
        orm.catalog_id = None
        await self._session.commit()
        await self._session.refresh(orm)
        return product_mapper.orm_to_entity(orm)
