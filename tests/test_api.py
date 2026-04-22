import pytest
import json
from src.app import create_app, db
from src.models.user import User


@pytest.fixture
def app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def auth_headers(client):
    """Create a user and return auth headers with JWT token."""
    # Create user
    client.post(
        "/api/users",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "Password123",
        },
    )

    # Login
    response = client.post(
        "/api/auth/login",
        json={"email": "test@example.com", "password": "Password123"},
    )
    token = json.loads(response.data)["token"]
    return {"Authorization": f"Bearer {token}"}


class TestUserEndpoints:
    def test_create_user(self, client):
        response = client.post(
            "/api/users",
            json={
                "username": "newuser",
                "email": "new@example.com",
                "password": "Password123",
            },
        )
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data["username"] == "newuser"

    def test_create_user_duplicate_email(self, client):
        client.post(
            "/api/users",
            json={
                "username": "user1",
                "email": "dupe@example.com",
                "password": "Password123",
            },
        )
        response = client.post(
            "/api/users",
            json={
                "username": "user2",
                "email": "dupe@example.com",
                "password": "Password123",
            },
        )
        assert response.status_code == 409

    def test_get_user(self, client):
        # Create user first
        create_resp = client.post(
            "/api/users",
            json={
                "username": "getme",
                "email": "getme@example.com",
                "password": "Password123",
            },
        )
        user_id = json.loads(create_resp.data)["id"]

        response = client.get(f"/api/users/{user_id}")
        assert response.status_code == 200

    def test_get_nonexistent_user(self, client):
        response = client.get("/api/users/9999")
        assert response.status_code == 404

    # TODO: Add tests for update_user
    # TODO: Add tests for delete_user
    # TODO: Add tests for login with wrong password


class TestProjectEndpoints:
    def test_create_project(self, client, auth_headers):
        response = client.post(
            "/api/projects",
            json={"name": "Test Project", "description": "A test project"},
            headers=auth_headers,
        )
        assert response.status_code == 201

    def test_create_project_no_auth(self, client):
        response = client.post(
            "/api/projects", json={"name": "Test Project"}
        )
        assert response.status_code == 401

    # TODO: Add tests for list, get, update, delete projects


class TestTaskEndpoints:
    """Task endpoint tests."""

    # TODO: Add tests for all task endpoints
    pass
