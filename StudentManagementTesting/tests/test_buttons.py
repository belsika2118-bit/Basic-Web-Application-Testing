
import pytest
import app as application


@pytest.fixture
def client(tmp_path):
    application.app.config["TESTING"] = True
    application.DATABASE = str(tmp_path / "button_test.db")
    application.init_db()

    return application.app.test_client()


def test_register_button_action(client):
    response = client.post("/register", data={
        "username": "buttonuser",
        "password": "Pass123"
    })

    assert response.status_code == 302


def test_login_button_action(client):
    client.post("/register", data={
        "username": "buttonuser",
        "password": "Pass123"
    })

    response = client.post("/login", data={
        "username": "buttonuser",
        "password": "Pass123"
    })

    assert response.status_code == 302
    assert "/dashboard" in response.location


def test_add_student_button_action(client):
    client.post("/register", data={
        "username": "buttonuser",
        "password": "Pass123"
    })

    client.post("/login", data={
        "username": "buttonuser",
        "password": "Pass123"
    })

    response = client.post("/students", data={
        "name": "Kumar",
        "email": "kumar@gmail.com",
        "course": "Java"
    })

    assert response.status_code == 200
