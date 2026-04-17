from decimal import Decimal
from unittest.mock import AsyncMock
from uuid import uuid4

import pytest

from inventory.application.dtos.product_dto import CreateProductDTO, UpdateProductDTO
from inventory.application.services.product_service import ProductService
from inventory.domain.entities.catalog import Catalog
from inventory.domain.entities.product import Product
from inventory.domain.exceptions import NotFoundError


@pytest.fixture
def mock_product_repo():
    return AsyncMock()


@pytest.fixture
def mock_catalog_repo():
    return AsyncMock()


@pytest.fixture
def service(mock_product_repo, mock_catalog_repo):
    return ProductService(mock_product_repo, mock_catalog_repo)


def make_product(**kwargs) -> Product:
    defaults = dict(id=uuid4(), name="Widget", description="", price=Decimal("9.99"), catalog_id=None)
    return Product(**{**defaults, **kwargs})


async def test_get_product_raises_not_found(service, mock_product_repo):
    mock_product_repo.get_by_id.return_value = None
    with pytest.raises(NotFoundError):
        await service.get_product(uuid4())


async def test_create_product_without_catalog(service, mock_product_repo):
    dto = CreateProductDTO(name="Gadget", description="Nice", price=Decimal("19.99"))
    mock_product_repo.save.side_effect = lambda p: p
    result = await service.create_product(dto)
    assert result.name == "Gadget"
    assert result.catalog_id is None


async def test_create_product_with_invalid_catalog_raises(service, mock_product_repo, mock_catalog_repo):
    mock_catalog_repo.get_by_id.return_value = None
    dto = CreateProductDTO(name="X", description="", price=Decimal("1.00"), catalog_id=uuid4())
    with pytest.raises(NotFoundError):
        await service.create_product(dto)


async def test_update_product_partial(service, mock_product_repo):
    product = make_product(name="Old", price=Decimal("5.00"))
    mock_product_repo.get_by_id.return_value = product
    mock_product_repo.save.side_effect = lambda p: p
    result = await service.update_product(product.id, UpdateProductDTO(price=Decimal("10.00")))
    assert result.price == Decimal("10.00")
    assert result.name == "Old"


async def test_assign_to_catalog(service, mock_product_repo, mock_catalog_repo):
    product = make_product()
    catalog = Catalog(id=uuid4(), name="Cat", description="")
    mock_product_repo.get_by_id.return_value = product
    mock_catalog_repo.get_by_id.return_value = catalog
    expected = make_product(catalog_id=catalog.id)
    mock_product_repo.assign_catalog.return_value = expected
    result = await service.assign_to_catalog(product.id, catalog.id)
    assert result.catalog_id == catalog.id


async def test_remove_from_catalog(service, mock_product_repo):
    product = make_product(catalog_id=uuid4())
    mock_product_repo.get_by_id.return_value = product
    expected = make_product(catalog_id=None)
    mock_product_repo.remove_catalog.return_value = expected
    result = await service.remove_from_catalog(product.id)
    assert result.catalog_id is None
