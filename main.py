from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from inventory.domain.exceptions import ConflictError, NotFoundError
from inventory.infrastructure.persistence.database import create_tables

# Import ORM models so metadata is populated before create_tables is called
import inventory.infrastructure.persistence.models.catalog_orm  # noqa: F401
import inventory.infrastructure.persistence.models.product_orm  # noqa: F401

from inventory.presentation.routers.catalog_router import router as catalog_router
from inventory.presentation.routers.product_router import router as product_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables()
    yield


app = FastAPI(
    title="Shop Inventory API",
    description="Manage shop catalogs and products using DDD + Onion architecture.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.exception_handler(NotFoundError)
async def not_found_handler(request: Request, exc: NotFoundError) -> JSONResponse:
    return JSONResponse(status_code=404, content={"detail": str(exc)})


@app.exception_handler(ConflictError)
async def conflict_handler(request: Request, exc: ConflictError) -> JSONResponse:
    return JSONResponse(status_code=409, content={"detail": str(exc)})


app.include_router(catalog_router)
app.include_router(product_router)


@app.get("/", tags=["Health"])
async def root() -> dict:
    return {"status": "ok", "docs": "/docs"}
