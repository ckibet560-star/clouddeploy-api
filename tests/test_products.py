import pytest
from models.user import User
from main import hash_password

@pytest.fixture
def auth_header(client, session):
    user = User(
        username="seller",
        email="seller@example.com",
        hashed_password=hash_password("seller123"),
        full_name="Seller User"
    )
    session.add(user)
    session.commit()

    res = client.post("/login", data={"username": "seller", "password": "seller123"})
    token = res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_create_product(client, auth_header):
    response = client.post(
        "/products",
        headers=auth_header,
        json={"name": "Wireless Mouse", "sku": "MS-001", "price": 25.0, "stock_quantity": 50, "category": "Accessories"}
    )
    assert response.status_code == 201
    assert response.json()["sku"] == "MS-001"

def test_get_product_not_found(client):
    response = client.get("/products/999")
    assert response.status_code == 404