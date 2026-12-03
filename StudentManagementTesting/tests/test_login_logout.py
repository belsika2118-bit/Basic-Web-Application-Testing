
import pytest
from app import app, init_db, get_db
from werkzeug.security import generate_password_hash


@pytest.fixture
def client(tmp_path):
    app.config["TESTING"] = True
    app.config["SECRET_KEY"] = "test-key"

    import app as application
    application.DATABASE = str(tmp_path / "login_test.db")

    init_db()

    with get_db() as db:
        db.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            ("testuser", generate_password_hash("Test123"))
        )

    with app.test_client() as client:
        yield client


def test_valid_login(client):
    response = client.post("/login", data={
        "username": "testuser",
        "password": "Test123"
    })

    assert response.status_code == 302
    assert "/dashboard" in response.location


def test_invalid_login(client):
    response = client.post("/login", data={
        "username": "wrong",
        "password": "wrong"
    })

    assert response.status_code == 401


def test_logout(client):
    client.post("/login", data={
        "username": "testuser",
        "password": "Test123"
    })

    response = client.get("/logout")

    assert response.status_code == 302
    assert "/login" in response.location


def test_dashboard_after_logout(client):
    client.post("/login", data={
        "username": "testuser",
        "password": "Test123"
    })

    client.get("/logout")

    response = client.get("/dashboard")

    assert response.status_code == 302
    assert "/login" in response.location
