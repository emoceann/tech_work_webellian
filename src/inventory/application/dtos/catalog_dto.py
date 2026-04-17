from dataclasses import dataclass
from uuid import UUID


@dataclass
class CreateCatalogDTO:
    name: str
    description: str


@dataclass
class UpdateCatalogDTO:
    name: str | None = None
    description: str | None = None
