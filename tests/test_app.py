
import pytest
from app import create_app
from app import models


@pytest.fixture
def client(tmp_path, monkeypatch):
    # Use a separate temporary database for testing
    test_database = tmp_path / "test_students.db"
    monkeypatch.setattr(models, "DATABASE", test_database)

    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_homepage(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Student Dashboard" in response.data


def test_add_student(client):
    response = client.post(
        "/add",
        data={
            "name": "John Doe",
            "email": "john@example.com",
            "course": "MCA",
            "year": "2"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"John Doe" in response.data
    assert b"john@example.com" in response.data


def test_duplicate_email(client):
    student_data = {
        "name": "John Doe",
        "email": "john@example.com",
        "course": "MCA",
        "year": "2"
    }

    client.post("/add", data=student_data)

    response = client.post(
        "/add",
        data=student_data,
        follow_redirects=True
    )

    assert b"This email is already registered." in response.data


def test_edit_student(client):
    client.post(
        "/add",
        data={
            "name": "John Doe",
            "email": "john@example.com",
            "course": "MCA",
            "year": "2"
        }
    )

    response = client.post(
        "/edit/1",
        data={
            "name": "John Smith",
            "email": "johnsmith@example.com",
            "course": "MCA",
            "year": "3"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"John Smith" in response.data
    assert b"johnsmith@example.com" in response.data


def test_delete_student(client):
    client.post(
        "/add",
        data={
            "name": "John Doe",
            "email": "john@example.com",
            "course": "MCA",
            "year": "2"
        }
    )

    response = client.post(
        "/delete/1",
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"John Doe" not in response.data


def test_invalid_academic_year(client):
    response = client.post(
        "/add",
        data={
            "name": "John Doe",
            "email": "john@example.com",
            "course": "MCA",
            "year": "10"
        },
        follow_redirects=True
    )

    assert b"Enter a valid academic year (1-6)." in response.data
