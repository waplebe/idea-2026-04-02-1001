import pytest
from fastapi.test import TestClient
from app import app

@pytest.fixture
def client():
    return TestClient(app)

async def test_read_tasks(client):
    response = await client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

async def test_create_task(client):
    new_task = {
        "title": "New Task",
        "description": "New Task Description"
    }
    response = await client.post("/tasks", json=new_task)
    assert response.status_code == 201
    assert response.json() == new_task

async def test_read_task(client):
    # Create a task first
    new_task = {
        "title": "Test Task",
        "description": "Test Task Description"
    }
    response = await client.post("/tasks", json=new_task)
    task_id = response.json()["id"]

    response = await client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json() == new_task

async def test_update_task(client):
    # Create a task first
    new_task = {
        "title": "Initial Task",
        "description": "Initial Task Description"
    }
    response = await client.post("/tasks", json=new_task)
    task_id = response.json()["id"]

    # Update the task
    updated_task = {
        "title": "Updated Task",
        "description": "Updated Task Description"
    }
    response = await client.put(f"/tasks/{task_id}", json=updated_task)
    assert response.status_code == 200
    assert response.json() == updated_task

async def test_delete_task(client):
    # Create a task first
    new_task = {
        "title": "Delete Task",
        "description": "Delete Task Description"
    }
    response = await client.post("/tasks", json=new_task)
    task_id = response.json()["id"]

    response = await client.delete(f"/tasks/{task_id}")
    assert response.status_code == 200
    response_json = response.json()
    assert response_json == {"message": "Task deleted"}

    # Verify that the task is deleted
    response = await client.get(f"/tasks/{task_id}")
    assert response.status_code == 404