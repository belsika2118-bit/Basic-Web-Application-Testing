
import pytest
import app as application


@pytest.fixture
def client(tmp_path):
    application.app.config["TESTING"] = True
    application.DATABASE = str(tmp_path / "session_test.db")
    application.init_db()

    client = application.app.test_client()

    client.post("/register", data={
        "username": "sessionuser",
        "password": "Pass123"
    })

    return client


def test_session_created_after_login(client):
    client.post("/login", data={
        "username": "sessionuser",
        "password": "Pass123"
    })

    with client.session_transaction() as session:
        assert "user_id" in session


def test_dashboard_access_without_login(client):
    response = client.get("/dashboard")

    assert response.status_code == 302
    assert "/login" in response.location


def test_session_removed_after_logout(client):
    client.post("/login", data={
        "username": "sessionuser",
        "password": "Pass123"
    })

    client.get("/logout")

    with client.session_transaction() as session:
        assert "user_id" not in session


def test_students_page_after_logout(client):
    client.post("/login", data={
        "username": "sessionuser",
        "password": "Pass123"
    })

    client.get("/logout")

    response = client.get("/students")

    assert response.status_code == 302
    assert "/login" in response.location
