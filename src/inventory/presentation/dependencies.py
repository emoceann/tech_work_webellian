from collections.abc import AsyncGenerator
from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from inventory.application.services.catalog_service import CatalogService
from inventory.application.services.product_service import ProductService
from inventory.infrastructure.persistence.database import get_session
from inventory.infrastructure.persistence.repositories.sqlalchemy_catalog_repo import SQLAlchemyCatalogRepository
from inventory.infrastructure.persistence.repositories.sqlalchemy_product_repo import SQLAlchemyProductRepository


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async for session in get_session():
        yield session


DBSession = Annotated[AsyncSession, Depends(get_db)]


def get_catalog_service(db: DBSession) -> CatalogService:
    return CatalogService(SQLAlchemyCatalogRepository(db))


def get_product_service(db: DBSession) -> ProductService:
    return ProductService(
        SQLAlchemyProductRepository(db),
        SQLAlchemyCatalogRepository(db),
    )


CatalogServiceDep = Annotated[CatalogService, Depends(get_catalog_service)]
ProductServiceDep = Annotated[ProductService, Depends(get_product_service)]
