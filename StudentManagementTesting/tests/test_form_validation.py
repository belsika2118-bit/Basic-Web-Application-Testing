
import pytest
import app as application


@pytest.fixture
def client(tmp_path):
    application.app.config["TESTING"] = True
    application.DATABASE = str(tmp_path / "validation_test.db")
    application.init_db()

    client = application.app.test_client()

    client.post("/register", data={
        "username": "studentuser",
        "password": "Pass123"
    })

    client.post("/login", data={
        "username": "studentuser",
        "password": "Pass123"
    })

    return client


def test_valid_student_form(client):
    response = client.post("/students", data={
        "name": "Arun Kumar",
        "email": "arun@gmail.com",
        "course": "Python"
    })

    assert response.status_code == 200


def test_empty_student_form(client):
    response = client.post("/students", data={
        "name": "",
        "email": "",
        "course": ""
    })

    assert response.status_code == 400


def test_invalid_email(client):
    response = client.post("/students", data={
        "name": "Arun",
        "email": "invalidemail",
        "course": "Python"
    })

    assert response.status_code == 400


def test_missing_course(client):
    response = client.post("/students", data={
        "name": "Arun",
        "email": "arun@gmail.com",
        "course": ""
    })

    assert response.status_code == 400
