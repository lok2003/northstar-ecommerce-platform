from fastapi.testclient import TestClient
import main
from main import app

client = TestClient(app)


class FakeCursor:
    def __init__(self):
        self.queries = []

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return None

    def execute(self, query, _params=None):
        self.queries.append(query)

    def fetchone(self):
        return None


class FakeConnection:
    def __init__(self):
        self.fake_cursor = FakeCursor()

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return None

    def cursor(self):
        return self.fake_cursor

    def commit(self):
        pass


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "auth"
    }


def test_metrics_endpoint():
    health_response = client.get("/health")
    assert health_response.status_code == 200

    response = client.get("/metrics")

    assert response.status_code == 200
    assert "# HELP" in response.text
    assert "# TYPE" in response.text
    assert "http_requests_total" in response.text

def test_register_user():
    response = client.post(
        "/register",
        json={
            "username": "lokesh",
            "password": "password123"
        }
    )

    assert response.status_code == 200
    assert response.json() == {"message": "registered"}


def test_register_creates_missing_users_table(monkeypatch):
    connection = FakeConnection()
    monkeypatch.setattr(main, "get_db_connection", lambda: connection)

    response = client.post(
        "/register",
        json={"username": "new-user", "password": "password123"},
    )

    assert response.status_code == 200
    assert connection.fake_cursor.queries[0].startswith(
        "CREATE TABLE IF NOT EXISTS users"
    )


def test_login_creates_missing_users_table(monkeypatch):
    connection = FakeConnection()
    monkeypatch.setattr(main, "get_db_connection", lambda: connection)

    response = client.post(
        "/login",
        json={"username": "missing-user", "password": "password123"},
    )

    assert response.status_code == 401
    assert connection.fake_cursor.queries[0].startswith(
        "CREATE TABLE IF NOT EXISTS users"
    )


def test_register_duplicate_user():
    client.post(
        "/register",
        json={
            "username": "lokesh",
            "password": "password123"
        }
    )

    response = client.post(
        "/register",
        json={
            "username": "lokesh",
            "password": "password123"
        }
    )

    assert response.status_code == 409
    assert response.json() == {
        "detail": "Username already exists"
    }

def test_register_short_password():
    response = client.post(
        "/register",
        json={
            "username": "testuser",
            "password": "123"
        }
    )

    assert response.status_code == 422
    assert response.json() == {
        "detail": "Password must be at least 8 characters"
    }

def test_login_user():
    client.post(
        "/register",
        json={
            "username": "loginuser",
            "password": "password123"
        }
    )

    response = client.post(
        "/login",
        json={
            "username": "loginuser",
            "password": "password123"
        }
    )

    assert response.status_code == 200
    assert "token" in response.json()

def test_login_invalid_password():
    client.post(
        "/register",
        json={
            "username": "wrongpassuser",
            "password": "password123"
        }
    )

    response = client.post(
        "/login",
        json={
            "username": "wrongpassuser",
            "password": "wrongpassword"
        }
    )

    assert response.status_code == 401
    assert response.json() == {
        "detail": "Invalid username or password"
    }

def test_verify_token():
    client.post(
        "/register",
        json={
            "username": "verifyuser",
            "password": "password123"
        }
    )

    login_response = client.post(
        "/login",
        json={
            "username": "verifyuser",
            "password": "password123"
        }
    )

    token = login_response.json()["token"]

    response = client.post(
        "/verify",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert response.json() == {"username": "verifyuser"}

def test_verify_invalid_token():
    response = client.post(
        "/verify",
        headers={
            "Authorization": "Bearer invalid-token"
        }
    )

    assert response.status_code == 401
    assert response.json() == {
        "detail": "Invalid or expired token"
    }

def test_verify_missing_token():
    response = client.post("/verify")

    assert response.status_code == 401
    assert response.json() == {
        "detail": "Bearer token required"
    }