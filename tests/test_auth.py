import pytest
from models.user import User
from main import hash_password

def test_login_success(client, session):
    user = User(
        username="testuser",
        email="test@example.com",
        hashed_password=hash_password("password123"),
        full_name="Test User"
    )
    session.add(user)
    session.commit()

    response = client.post("/login", data={"username": "testuser", "password": "password123"})
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_invalid_password(client, session):
    user = User(
        username="testuser2",
        email="test2@example.com",
        hashed_password=hash_password("password123"),
        full_name="Test User 2"
    )
    session.add(user)
    session.commit()

    response = client.post("/login", data={"username": "testuser2", "password": "wrongpassword"})
    assert response.status_code == 400