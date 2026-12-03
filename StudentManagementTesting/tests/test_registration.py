
import pytest
import app as application


@pytest.fixture
def client(tmp_path):
    application.app.config["TESTING"] = True
    application.DATABASE = str(tmp_path / "register_test.db")
    application.init_db()

    return application.app.test_client()


def test_valid_registration(client):
    response = client.post("/register", data={
        "username": "newuser",
        "password": "Pass123"
    })

    assert response.status_code == 302
    assert "/login" in response.location


def test_duplicate_registration(client):
    client.post("/register", data={
        "username": "newuser",
        "password": "Pass123"
    })

    response = client.post("/register", data={
        "username": "newuser",
        "password": "Another123"
    })

    assert response.status_code == 409


def test_empty_registration(client):
    response = client.post("/register", data={
        "username": "",
        "password": ""
    })

    assert response.status_code == 400


def test_registration_page_load(client):
    response = client.get("/register")

    assert response.status_code == 200
