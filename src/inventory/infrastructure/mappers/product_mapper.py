from decimal import Decimal
from uuid import UUID

from inventory.domain.entities.product import Product
from inventory.infrastructure.persistence.models.product_orm import ProductORM


def orm_to_entity(orm: ProductORM) -> Product:
    return Product(
        id=UUID(orm.id),
        name=orm.name,
        description=orm.description,
        price=Decimal(str(orm.price)),
        catalog_id=UUID(orm.catalog_id) if orm.catalog_id else None,
    )


def entity_to_orm(entity: Product) -> ProductORM:
    return ProductORM(
        id=str(entity.id),
        name=entity.name,
        description=entity.description,
        price=float(entity.price),
        catalog_id=str(entity.catalog_id) if entity.catalog_id else None,
    )
