from fastapi.testclient import TestClient
import pytest
import main

app = main.app

client = TestClient(app)

@pytest.fixture
def product_payload():
    main.products.clear()
    main.next_id = 1
    return {
        "name": "Test Product",
        "price": '25.50',
        "category": "Test Category"
    }

def test_create_product(product_payload):
    response = client.post("/products", json=product_payload)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == product_payload["name"]
    assert data["price"] == product_payload["price"]
    assert data["category"] == product_payload["category"]

def test_create_product_invalid_price(product_payload):
    product_payload["price"] = '0'  # Invalid price
    response = client.post("/products", json=product_payload)
    assert response.status_code == 422  # Unprocessable Entity

def test_get_products_by_category(product_payload):
    client.post("/products", json=product_payload)
    other_product = {**product_payload, "name": "Other Product", "category": "Other Category"}
    client.post("/products", json=other_product)

    response = client.get("/products", params={"category": "Test Category"})

    assert response.status_code == 200
    assert [product["name"] for product in response.json()] == ["Test Product"]

def test_get_products_without_category_filter(product_payload):
    client.post("/products", json=product_payload)
    other_product = {**product_payload, "name": "Other Product", "category": "Other Category"}
    client.post("/products", json=other_product)

    response = client.get("/products")

    assert response.status_code == 200
    assert [product["name"] for product in response.json()] == ["Test Product", "Other Product"]

def test_get_products_with_nonexistent_category(product_payload):
    client.post("/products", json=product_payload)

    response = client.get("/products", params={"category": "Nonexistent Category"})

    assert response.status_code == 200
    assert response.json() == []

def test_get_product_by_id(product_payload):
    response = client.post("/products", json=product_payload)
    product_id = response.json()["id"]

    response = client.get(f"/products/{product_id}")

    assert response.status_code == 200
    assert response.json()["id"] == product_id

def test_get_product_by_nonexistent_id():
    response = client.get("/products/999")
    assert response.status_code == 404

def test_get_product_by_invalid_id():
    response = client.get("/products/invalid")
    assert response.status_code == 422

def test_update_product(product_payload):
    response = client.post("/products", json=product_payload)
    product_id = response.json()["id"]

    updated_product = {**product_payload, "name": "Updated Product", "price": '30.00'}
    response = client.put(f"/products/{product_id}", json=updated_product)

    assert response.status_code == 200
    assert response.json()["name"] == "Updated Product"
    assert response.json()["price"] == '30.00'

def test_update_product_nonexistent_id(product_payload):
    updated_product = {**product_payload, "name": "Updated Product", "price": '30.00'}
    response = client.put("/products/999", json=updated_product)

    assert response.status_code == 404

def test_update_product_invalid_price(product_payload):
    response = client.post("/products", json=product_payload)
    product_id = response.json()["id"]

    updated_product = {**product_payload, "price": '0'}  # Invalid price
    response = client.put(f"/products/{product_id}", json=updated_product)

    assert response.status_code == 422  # Unprocessable Entity

def test_delete_product(product_payload):
    response = client.post("/products", json=product_payload)
    product_id = response.json()["id"]

    response = client.delete(f"/products/{product_id}")

    assert response.status_code == 204

    response = client.get(f"/products/{product_id}")
    assert response.status_code == 404

def test_delete_product_nonexistent_id():
    response = client.delete("/products/999")
    assert response.status_code == 404