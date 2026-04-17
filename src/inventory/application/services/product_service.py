from uuid import UUID, uuid4

from inventory.application.dtos.product_dto import CreateProductDTO, UpdateProductDTO
from inventory.domain.entities.product import Product
from inventory.domain.exceptions import NotFoundError
from inventory.domain.repositories.catalog_repository import CatalogRepository
from inventory.domain.repositories.product_repository import ProductRepository


class ProductService:
    def __init__(self, product_repo: ProductRepository, catalog_repo: CatalogRepository) -> None:
        self._product_repo = product_repo
        self._catalog_repo = catalog_repo

    async def list_products(self, catalog_id: UUID | None = None) -> list[Product]:
        return await self._product_repo.get_all(catalog_id)

    async def get_product(self, product_id: UUID) -> Product:
        product = await self._product_repo.get_by_id(product_id)
        if product is None:
            raise NotFoundError("Product", product_id)
        return product

    async def create_product(self, dto: CreateProductDTO) -> Product:
        if dto.catalog_id is not None:
            catalog = await self._catalog_repo.get_by_id(dto.catalog_id)
            if catalog is None:
                raise NotFoundError("Catalog", dto.catalog_id)
        product = Product(
            id=uuid4(),
            name=dto.name,
            description=dto.description,
            price=dto.price,
            catalog_id=dto.catalog_id,
        )
        return await self._product_repo.save(product)

    async def update_product(self, product_id: UUID, dto: UpdateProductDTO) -> Product:
        product = await self.get_product(product_id)
        if dto.name is not None:
            product.name = dto.name
        if dto.description is not None:
            product.description = dto.description
        if dto.price is not None:
            product.price = dto.price
        return await self._product_repo.save(product)

    async def delete_product(self, product_id: UUID) -> None:
        await self.get_product(product_id)
        await self._product_repo.delete(product_id)

    async def assign_to_catalog(self, product_id: UUID, catalog_id: UUID) -> Product:
        await self.get_product(product_id)
        catalog = await self._catalog_repo.get_by_id(catalog_id)
        if catalog is None:
            raise NotFoundError("Catalog", catalog_id)
        return await self._product_repo.assign_catalog(product_id, catalog_id)

    async def remove_from_catalog(self, product_id: UUID) -> Product:
        await self.get_product(product_id)
        return await self._product_repo.remove_catalog(product_id)
