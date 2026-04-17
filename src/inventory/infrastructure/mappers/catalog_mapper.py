from uuid import UUID

from inventory.domain.entities.catalog import Catalog
from inventory.infrastructure.persistence.models.catalog_orm import CatalogORM


def orm_to_entity(orm: CatalogORM) -> Catalog:
    return Catalog(id=UUID(orm.id), name=orm.name, description=orm.description)


def entity_to_orm(entity: Catalog) -> CatalogORM:
    return CatalogORM(id=str(entity.id), name=entity.name, description=entity.description)
