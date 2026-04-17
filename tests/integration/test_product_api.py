import pytest
from httpx import AsyncClient


async def _create_catalog(client: AsyncClient, name: str = "Test Catalog") -> dict:
    resp = await client.post("/catalogs", json={"name": name})
    assert resp.status_code == 201
    return resp.json()


async def _create_product(client: AsyncClient, **kwargs) -> dict:
    payload = {"name": "Widget", "description": "A widget", "price": "9.99", **kwargs}
    resp = await client.post("/products", json=payload)
    assert resp.status_code == 201
    return resp.json()


async def test_create_and_list_products(client: AsyncClient):
    await _create_product(client, name="A")
    await _create_product(client, name="B")
    resp = await client.get("/products")
    assert resp.status_code == 200
    assert len(resp.json()) == 2


async def test_get_product_not_found(client: AsyncClient):
    resp = await client.get("/products/00000000-0000-0000-0000-000000000000")
    assert resp.status_code == 404


async def test_update_product(client: AsyncClient):
    product = await _create_product(client)
    resp = await client.put(f"/products/{product['id']}", json={"name": "Updated", "price": "19.99"})
    assert resp.status_code == 200
    assert resp.json()["name"] == "Updated"
    assert resp.json()["price"] == "19.99"


async def test_delete_product(client: AsyncClient):
    product = await _create_product(client)
    resp = await client.delete(f"/products/{product['id']}")
    assert resp.status_code == 204

    resp = await client.get(f"/products/{product['id']}")
    assert resp.status_code == 404


async def test_assign_and_remove_catalog(client: AsyncClient):
    catalog = await _create_catalog(client)
    product = await _create_product(client)

    resp = await client.put(f"/products/{product['id']}/catalog/{catalog['id']}")
    assert resp.status_code == 200
    assert resp.json()["catalog_id"] == catalog["id"]

    resp = await client.get("/products", params={"catalog_id": catalog["id"]})
    assert resp.status_code == 200
    assert len(resp.json()) == 1

    resp = await client.delete(f"/products/{product['id']}/catalog")
    assert resp.status_code == 200
    assert resp.json()["catalog_id"] is None


async def test_create_product_with_invalid_catalog(client: AsyncClient):
    resp = await client.post(
        "/products",
        json={"name": "X", "price": "1.00", "catalog_id": "00000000-0000-0000-0000-000000000000"},
    )
    assert resp.status_code == 404
