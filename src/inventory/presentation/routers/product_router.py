from uuid import UUID

from fastapi import APIRouter, status

from inventory.application.dtos.product_dto import CreateProductDTO, UpdateProductDTO
from inventory.presentation.dependencies import ProductServiceDep
from inventory.presentation.schemas.product_schema import ProductCreate, ProductResponse, ProductUpdate

router = APIRouter(prefix="/products", tags=["Products"])


@router.get("", response_model=list[ProductResponse])
async def list_products(service: ProductServiceDep, catalog_id: UUID | None = None) -> list[ProductResponse]:
    products = await service.list_products(catalog_id)
    return [_to_response(p) for p in products]


@router.post("", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
async def create_product(body: ProductCreate, service: ProductServiceDep) -> ProductResponse:
    product = await service.create_product(
        CreateProductDTO(name=body.name, description=body.description, price=body.price, catalog_id=body.catalog_id)
    )
    return _to_response(product)


@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(product_id: UUID, service: ProductServiceDep) -> ProductResponse:
    return _to_response(await service.get_product(product_id))


@router.put("/{product_id}", response_model=ProductResponse)
async def update_product(product_id: UUID, body: ProductUpdate, service: ProductServiceDep) -> ProductResponse:
    product = await service.update_product(
        product_id, UpdateProductDTO(name=body.name, description=body.description, price=body.price)
    )
    return _to_response(product)


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(product_id: UUID, service: ProductServiceDep) -> None:
    await service.delete_product(product_id)


@router.put("/{product_id}/catalog/{catalog_id}", response_model=ProductResponse)
async def assign_catalog(product_id: UUID, catalog_id: UUID, service: ProductServiceDep) -> ProductResponse:
    return _to_response(await service.assign_to_catalog(product_id, catalog_id))


@router.delete("/{product_id}/catalog", response_model=ProductResponse)
async def remove_catalog(product_id: UUID, service: ProductServiceDep) -> ProductResponse:
    return _to_response(await service.remove_from_catalog(product_id))


def _to_response(product) -> ProductResponse:
    return ProductResponse(
        id=product.id,
        name=product.name,
        description=product.description,
        price=product.price,
        catalog_id=product.catalog_id,
    )
