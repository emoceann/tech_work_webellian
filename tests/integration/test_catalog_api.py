import pytest
from httpx import AsyncClient


async def test_create_and_list_catalog(client: AsyncClient):
    resp = await client.post("/catalogs", json={"name": "Electronics", "description": "Tech stuff"})
    assert resp.status_code == 201
    data = resp.json()
    assert data["name"] == "Electronics"

    resp = await client.get("/catalogs")
    assert resp.status_code == 200
    assert len(resp.json()) == 1


async def test_get_catalog(client: AsyncClient):
    resp = await client.post("/catalogs", json={"name": "Books"})
    catalog_id = resp.json()["id"]

    resp = await client.get(f"/catalogs/{catalog_id}")
    assert resp.status_code == 200
    assert resp.json()["name"] == "Books"


async def test_get_catalog_not_found(client: AsyncClient):
    resp = await client.get("/catalogs/00000000-0000-0000-0000-000000000000")
    assert resp.status_code == 404


async def test_update_catalog(client: AsyncClient):
    resp = await client.post("/catalogs", json={"name": "Old Name"})
    catalog_id = resp.json()["id"]

    resp = await client.put(f"/catalogs/{catalog_id}", json={"name": "New Name"})
    assert resp.status_code == 200
    assert resp.json()["name"] == "New Name"


async def test_delete_catalog(client: AsyncClient):
    resp = await client.post("/catalogs", json={"name": "To Delete"})
    catalog_id = resp.json()["id"]

    resp = await client.delete(f"/catalogs/{catalog_id}")
    assert resp.status_code == 204

    resp = await client.get(f"/catalogs/{catalog_id}")
    assert resp.status_code == 404
