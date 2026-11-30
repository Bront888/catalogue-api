# Catalogue API

A small FastAPI service for creating and managing products. The application is
defined in [main.py](main.py). Product data is stored in memory and is cleared
when the application restarts.

## Requirements

- Python 3.15 or newer

## Setup

Create and activate a virtual environment, then install the dependencies:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run

Start the development server from the project directory:

```powershell
fastapi dev main.py
```

The API is available at <http://127.0.0.1:8000>. Interactive documentation:

- Swagger UI: <http://127.0.0.1:8000/docs>
- ReDoc: <http://127.0.0.1:8000/redoc>

## Endpoints

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/` | Health message |
| `POST` | `/products` | Create a product; returns `201`, or `422` for invalid data |
| `GET` | `/products` | List products; optionally filter by exact category |
| `GET` | `/products/{product_id}` | Get a product; returns `404` if it does not exist |
| `PUT` | `/products/{product_id}` | Replace a product; returns `404` if it does not exist |
| `DELETE` | `/products/{product_id}` | Delete a product; returns `204`, or `404` if it does not exist |

Product requests require a non-empty `name`, a positive `price` with up to two
decimal places and at most 12 digits, and a `category`. `in_stock` is optional
and defaults to `true`. Listing with a category that has no matches returns an
empty list. Product IDs are integers; a malformed ID returns `422`, while a
valid but missing ID returns `404`.

## Examples

Create a product:

```bash
curl -X POST "http://127.0.0.1:8000/products" \
  -H "Content-Type: application/json" \
  -d '{"name":"Notebook","price":"4.50","category":"Stationery","in_stock":true}'
```

List products in a category:

```bash
curl "http://127.0.0.1:8000/products?category=Stationery"
```

Get, update, or delete a product by its ID:

```bash
curl "http://127.0.0.1:8000/products/1"

curl -X PUT "http://127.0.0.1:8000/products/1" \
  -H "Content-Type: application/json" \
  -d '{"name":"Notebook","price":"5.00","category":"Stationery"}'

curl -X DELETE "http://127.0.0.1:8000/products/1"
```

## Tests

Run the API tests with:

```powershell
python -m pytest -q test_main.py
```
