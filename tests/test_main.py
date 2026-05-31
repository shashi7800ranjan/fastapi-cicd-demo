from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "FastAPI CI/CD Demo"
    }


def test_health():
    response = client.get("/health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "healthy"
    }


def test_users():
    response = client.get("/users")

    assert response.status_code == 200

    data = response.json()

    assert len(data["users"]) == 2