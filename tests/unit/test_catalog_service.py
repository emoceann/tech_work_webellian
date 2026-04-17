from unittest.mock import AsyncMock
from uuid import uuid4

import pytest

from inventory.application.dtos.catalog_dto import CreateCatalogDTO, UpdateCatalogDTO
from inventory.application.services.catalog_service import CatalogService
from inventory.domain.entities.catalog import Catalog
from inventory.domain.exceptions import NotFoundError


@pytest.fixture
def mock_repo():
    return AsyncMock()


@pytest.fixture
def service(mock_repo):
    return CatalogService(mock_repo)


async def test_list_catalogs_returns_all(service, mock_repo):
    catalogs = [Catalog(id=uuid4(), name="A", description=""), Catalog(id=uuid4(), name="B", description="")]
    mock_repo.get_all.return_value = catalogs
    result = await service.list_catalogs()
    assert result == catalogs


async def test_get_catalog_raises_not_found(service, mock_repo):
    mock_repo.get_by_id.return_value = None
    with pytest.raises(NotFoundError):
        await service.get_catalog(uuid4())


async def test_create_catalog(service, mock_repo):
    dto = CreateCatalogDTO(name="Electronics", description="All electronics")
    mock_repo.save.side_effect = lambda c: c
    result = await service.create_catalog(dto)
    assert result.name == "Electronics"
    assert result.description == "All electronics"
    mock_repo.save.assert_awaited_once()


async def test_update_catalog_partial(service, mock_repo):
    existing = Catalog(id=uuid4(), name="Old", description="Old desc")
    mock_repo.get_by_id.return_value = existing
    mock_repo.save.side_effect = lambda c: c
    result = await service.update_catalog(existing.id, UpdateCatalogDTO(name="New"))
    assert result.name == "New"
    assert result.description == "Old desc"


async def test_delete_catalog_calls_delete(service, mock_repo):
    existing = Catalog(id=uuid4(), name="X", description="")
    mock_repo.get_by_id.return_value = existing
    await service.delete_catalog(existing.id)
    mock_repo.delete.assert_awaited_once_with(existing.id)
