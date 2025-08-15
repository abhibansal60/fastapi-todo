import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database.connection import get_db, Base
from app.main import app

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def test_create_todo():
    response = client.post(
        "/api/v1/todos/",
        json={"title": "Test Todo", "description": "This is a test"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Todo"
    assert data["description"] == "This is a test"
    assert data["completed"] is False
    assert "id" in data


def test_get_todos():
    client.post("/api/v1/todos/", json={"title": "Todo 1"})
    client.post("/api/v1/todos/", json={"title": "Todo 2"})
    
    response = client.get("/api/v1/todos/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


def test_get_todo_by_id():
    response = client.post("/api/v1/todos/", json={"title": "Test Todo"})
    todo_id = response.json()["id"]
    
    response = client.get(f"/api/v1/todos/{todo_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Todo"


def test_update_todo():
    response = client.post("/api/v1/todos/", json={"title": "Original Title"})
    todo_id = response.json()["id"]
    
    response = client.put(
        f"/api/v1/todos/{todo_id}",
        json={"title": "Updated Title", "completed": True}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["completed"] is True


def test_delete_todo():
    response = client.post("/api/v1/todos/", json={"title": "To be deleted"})
    todo_id = response.json()["id"]
    
    response = client.delete(f"/api/v1/todos/{todo_id}")
    assert response.status_code == 204
    
    response = client.get(f"/api/v1/todos/{todo_id}")
    assert response.status_code == 404


def test_get_completed_todos():
    client.post("/api/v1/todos/", json={"title": "Completed", "completed": True})
    client.post("/api/v1/todos/", json={"title": "Pending", "completed": False})
    
    response = client.get("/api/v1/todos/status/completed")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["completed"] is True


def test_get_pending_todos():
    client.post("/api/v1/todos/", json={"title": "Completed", "completed": True})
    client.post("/api/v1/todos/", json={"title": "Pending", "completed": False})
    
    response = client.get("/api/v1/todos/status/pending")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["completed"] is False
