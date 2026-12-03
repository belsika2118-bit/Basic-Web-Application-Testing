
import io
import pytest
import app as application


@pytest.fixture
def client(tmp_path):
    application.app.config["TESTING"] = True
    application.DATABASE = str(tmp_path / "upload_test.db")
    application.app.config["UPLOAD_FOLDER"] = str(
        tmp_path / "uploads"
    )

    application.init_db()

    import os
    os.makedirs(application.app.config["UPLOAD_FOLDER"], exist_ok=True)

    client = application.app.test_client()

    client.post("/register", data={
        "username": "uploaduser",
        "password": "Pass123"
    })

    client.post("/login", data={
        "username": "uploaduser",
        "password": "Pass123"
    })

    return client


def test_valid_pdf_upload(client):
    response = client.post(
        "/upload",
        data={
            "file": (
                io.BytesIO(b"sample pdf content"),
                "document.pdf"
            )
        },
        content_type="multipart/form-data"
    )

    assert response.status_code == 302


def test_invalid_file_upload(client):
    response = client.post(
        "/upload",
        data={
            "file": (
                io.BytesIO(b"sample content"),
                "malware.exe"
            )
        },
        content_type="multipart/form-data"
    )

    assert response.status_code == 302


def test_empty_file_upload(client):
    response = client.post(
        "/upload",
        data={
            "file": (
                io.BytesIO(b""),
                ""
            )
        },
        content_type="multipart/form-data"
    )

    assert response.status_code == 302


def test_upload_without_login(client):
    client.get("/logout")

    response = client.post(
        "/upload",
        data={
            "file": (
                io.BytesIO(b"sample"),
                "document.pdf"
            )
        },
        content_type="multipart/form-data"
    )

    assert response.status_code == 302
    assert "/login" in response.location
