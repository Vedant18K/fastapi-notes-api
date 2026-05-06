import pytest
from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture
def create_note(client):
    response = client.post("/notes/" , json={ "title": "Fixture Note", "content": "This note was created from fixture."})
    return response.json()