from dataclasses import dataclass
from uuid import UUID


@dataclass
class Catalog:
    id: UUID
    name: str
    description: str
