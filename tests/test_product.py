from app.models.product import Product
from app.schemas.product import ProductCreate
from app.crud.product import create_product, get_product, update_product, delete_product
from sqlalchemy.orm import Session

def test_create_product(db: Session):
    product = ProductCreate(name="Test Product", price=10.0, stock=100, category="Test Category")
    created_product = create_product(db, product)
    assert created_product.name == product.name
    assert created_product.price == product.price
    assert created_product.stock == product.stock
    assert created_product.category == product.category

def test_get_product(db: Session):
    product = ProductCreate(name="Test Product", price=10.0, stock=100, category="Test Category")
    created_product = create_product(db, product)
    retrieved_product = get_product(db, created_product.id)
    assert retrieved_product.name == product.name
    assert retrieved_product.price == product.price
    assert retrieved_product.stock == product.stock
    assert retrieved_product.category == product.category

def test_update_product(db: Session):
    product = ProductCreate(name="Test Product", price=10.0, stock=100, category="Test Category")
    created_product = create_product(db, product)
    updated_product = ProductCreate(name="Updated Product", price=20.0, stock=200, category="Updated Category")
    result = update_product(db, created_product.id, updated_product)
    assert result.name == updated_product.name
    assert result.price == updated_product.price
    assert result.stock == updated_product.stock
    assert result.category == updated_product.category

def test_delete_product(db: Session):
    product = ProductCreate(name="Test Product", price=10.0, stock=100, category="Test Category")
    created_product = create_product(db, product)
    delete_product(db, created_product.id)
    assert get_product(db, created_product.id) is None