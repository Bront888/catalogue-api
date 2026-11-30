from fastapi.testclient import TestClient
import pytest
import main

app = main.app

client = TestClient(app)

@pytest.fixture
def test_product():
    main.products.clear()
    main.next_id = 1
    return {
        "name": "Test Product",
        "price": '25.50',
        "category": "Test Category"
    }

def test_create_product(test_product):
    response = client.post("/products", json=test_product)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == test_product["name"]
    assert data["price"] == test_product["price"]
    assert data["category"] == test_product["category"]

def test_create_product_invalid_price(test_product):
    test_product["price"] = '0'  # Invalid price
    response = client.post("/products", json=test_product)
    assert response.status_code == 422  # Unprocessable Entity

def test_get_products_by_category(test_product):
    client.post("/products", json=test_product)
    other_product = {**test_product, "name": "Other Product", "category": "Other Category"}
    client.post("/products", json=other_product)

    response = client.get("/products", params={"category": "Test Category"})

    assert response.status_code == 200
    assert [product["name"] for product in response.json()] == ["Test Product"]

def test_get_products_without_category_filter(test_product):
    client.post("/products", json=test_product)
    other_product = {**test_product, "name": "Other Product", "category": "Other Category"}
    client.post("/products", json=other_product)

    response = client.get("/products")

    assert response.status_code == 200
    assert [product["name"] for product in response.json()] == ["Test Product", "Other Product"]

def test_get_products_with_nonexistent_category(test_product):
    client.post("/products", json=test_product)

    response = client.get("/products", params={"category": "Nonexistent Category"})

    assert response.status_code == 200
    assert response.json() is None
