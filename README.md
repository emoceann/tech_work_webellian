## Run Locally

```bash
# Install dependencies
uv pip install -e ".[dev]"

# Start the server
uvicorn main:app --reload
```

Open **http://localhost:8000/docs** for the interactive Swagger UI.

## Run with Docker

```bash
docker build -t inventory .
docker run -p 8000:8000 inventory
```

## Run Tests

```bash
pytest tests/ -v
```

## API Endpoints

### Catalogs

| Method | Path | Description |
|--------|------|-------------|
| GET | `/catalogs` | List all catalogs |
| POST | `/catalogs` | Create a catalog |
| GET | `/catalogs/{id}` | Get a catalog |
| PUT | `/catalogs/{id}` | Update a catalog |
| DELETE | `/catalogs/{id}` | Delete a catalog |

### Products

| Method | Path | Description |
|--------|------|-------------|
| GET | `/products` | List products (filter by `?catalog_id=`) |
| POST | `/products` | Create a product |
| GET | `/products/{id}` | Get a product |
| PUT | `/products/{id}` | Update a product |
| DELETE | `/products/{id}` | Delete a product |
| PUT | `/products/{id}/catalog/{catalog_id}` | Assign product to catalog |
| DELETE | `/products/{id}/catalog` | Remove product from catalog |
