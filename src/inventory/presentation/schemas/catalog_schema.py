from uuid import UUID

from pydantic import BaseModel, Field


class CatalogCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: str = Field(default="", max_length=1000)


class CatalogUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=1000)


class CatalogResponse(BaseModel):
    id: UUID
    name: str
    description: str

    model_config = {"from_attributes": True}
