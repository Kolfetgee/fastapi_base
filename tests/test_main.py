import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, FastAPI"}

def test_get_item_success():
    response = client.get("/items/1")
    assert response.status_code == 200
    assert response.json() == {"name": "phone", "price": 100}

def test_get_item_not_found():
    response = client.get("/items/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Item is not found"}

def test_get_item_invalid_id():
    response = client.get("/items/abc")
    assert response.status_code == 422
    assert "detail" in response.json()

def test_post_item_valid():
    body = {
        "name": "Nik",
        "price": 22.2,
        "is_offer": True,
            }
    response = client.post("/items/", json=body)
    assert response.status_code == 200
    assert response.json() == {
                                "name": "Nik",
                                "price": 22.2,
                                "is_offer": True,
                                }


def test_post_item_invalid():
    body = {
        "name": "Nik",
        "price": "wrong",
    }
    response = client.post("/items/", json=body)
    assert response.status_code == 422
    assert "detail" in response.json()


def test_post_user_valid():
    body = {
        "username": "Moni",
        "email": "moni@gmail.com"
    }
    response = client.post("/users/", json=body)
    assert response.status_code == 200
    assert response.json() == {
            "username": "Moni",
            "email": "moni@gmail.com",
            "items": []
        }



def test_post_user_invalid():
    body = {
        "email": "moni@gmail.com"
    }
    response = client.post("/users/", json=body)
    assert response.status_code == 422
    assert "detail" in response.json()

def test_post_order_valid():
    body = {
        "user": {
            "username": "Moni",
            "email": "moni@gmail.com",
            "items": []
        },
        "items": [],
        "total_price": 22.2
    }
    response = client.post("/orders/", json=body)
    assert response.status_code == 200
    assert response.json() == {
        "user": {
            "username": "Moni",
            "email": "moni@gmail.com",
            "items": []
        },
        "items": [],
        "total_price": 22.2
    }

def test_post_order_invalid():
    body = {
        "items": [],
        "total_price": 22.2
    }
    response = client.post("/orders/", json=body)
    assert response.status_code == 422
    assert "detail" in response.json()