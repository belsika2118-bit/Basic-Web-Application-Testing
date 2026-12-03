
import pytest
import app as application


@pytest.fixture
def client(tmp_path):
    application.app.config["TESTING"] = True
    application.DATABASE = str(tmp_path / "browser_test.db")
    application.init_db()

    return application.app.test_client()


def test_page_response(client):
    response = client.get("/login")

    assert response.status_code == 200
    assert b"Login" in response.data


def test_register_page_response(client):
    response = client.get("/register")

    assert response.status_code == 200
    assert b"Registration" in response.data


def test_students_page_response(client):
    client.post("/register", data={
        "username": "browseruser",
        "password": "Pass123"
    })

    client.post("/login", data={
        "username": "browseruser",
        "password": "Pass123"
    })

    response = client.get("/students")

    assert response.status_code == 200
