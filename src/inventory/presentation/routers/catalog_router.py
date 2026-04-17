from uuid import UUID

from fastapi import APIRouter, status

from inventory.application.dtos.catalog_dto import CreateCatalogDTO, UpdateCatalogDTO
from inventory.presentation.dependencies import CatalogServiceDep
from inventory.presentation.schemas.catalog_schema import CatalogCreate, CatalogResponse, CatalogUpdate

router = APIRouter(prefix="/catalogs", tags=["Catalogs"])


@router.get("", response_model=list[CatalogResponse])
async def list_catalogs(service: CatalogServiceDep) -> list[CatalogResponse]:
    catalogs = await service.list_catalogs()
    return [CatalogResponse(id=c.id, name=c.name, description=c.description) for c in catalogs]


@router.post("", response_model=CatalogResponse, status_code=status.HTTP_201_CREATED)
async def create_catalog(body: CatalogCreate, service: CatalogServiceDep) -> CatalogResponse:
    catalog = await service.create_catalog(CreateCatalogDTO(name=body.name, description=body.description))
    return CatalogResponse(id=catalog.id, name=catalog.name, description=catalog.description)


@router.get("/{catalog_id}", response_model=CatalogResponse)
async def get_catalog(catalog_id: UUID, service: CatalogServiceDep) -> CatalogResponse:
    catalog = await service.get_catalog(catalog_id)
    return CatalogResponse(id=catalog.id, name=catalog.name, description=catalog.description)


@router.put("/{catalog_id}", response_model=CatalogResponse)
async def update_catalog(catalog_id: UUID, body: CatalogUpdate, service: CatalogServiceDep) -> CatalogResponse:
    catalog = await service.update_catalog(catalog_id, UpdateCatalogDTO(name=body.name, description=body.description))
    return CatalogResponse(id=catalog.id, name=catalog.name, description=catalog.description)


@router.delete("/{catalog_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_catalog(catalog_id: UUID, service: CatalogServiceDep) -> None:
    await service.delete_catalog(catalog_id)
