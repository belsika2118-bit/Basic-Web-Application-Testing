
import pytest
import app as application


@pytest.fixture
def client(tmp_path):
    application.app.config["TESTING"] = True
    application.DATABASE = str(tmp_path / "navigation_test.db")
    application.init_db()

    client = application.app.test_client()

    client.post("/register", data={
        "username": "navuser",
        "password": "Pass123"
    })

    client.post("/login", data={
        "username": "navuser",
        "password": "Pass123"
    })

    return client


def test_dashboard_navigation(client):
    response = client.get("/dashboard")
    assert response.status_code == 200


def test_students_navigation(client):
    response = client.get("/students")
    assert response.status_code == 200


def test_logout_navigation(client):
    response = client.get("/logout")
    assert response.status_code == 302
    assert "/login" in response.location


def test_login_page_navigation(client):
    response = client.get("/login")
    assert response.status_code == 200
