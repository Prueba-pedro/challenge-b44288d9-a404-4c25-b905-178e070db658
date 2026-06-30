from app.api.product import create_product_endpoint, get_product_endpoint, update_product_endpoint, delete_product_endpoint
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_product_endpoint():
    response = client.post('/products/', json={"name": "Test Product", "price": 10.0, "stock": 100, "category": "Test Category"})
    assert response.status_code == 200
    assert response.json()['name'] == "Test Product"

def test_get_product_endpoint():
    response = client.get('/products/1')
    assert response.status_code == 200
    assert response.json()['name'] == "Test Product"

def test_update_product_endpoint():
    response = client.put('/products/1', json={"name": "Updated Product", "price": 20.0, "stock": 200, "category": "Updated Category"})
    assert response.status_code == 200
    assert response.json()['name'] == "Updated Product"

def test_delete_product_endpoint():
    response = client.delete('/products/1')
    assert response.status_code == 200
    assert response.json()['name'] == "Updated Product"