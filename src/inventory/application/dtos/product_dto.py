from dataclasses import dataclass
from decimal import Decimal
from uuid import UUID


@dataclass
class CreateProductDTO:
    name: str
    description: str
    price: Decimal
    catalog_id: UUID | None = None


@dataclass
class UpdateProductDTO:
    name: str | None = None
    description: str | None = None
    price: Decimal | None = None
