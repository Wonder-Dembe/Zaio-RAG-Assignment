from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_home_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["endpoint"] == "POST /ask"

def test_empty_question():
    response = client.post(
        "/ask",
        json={"question": ""}
    )
    assert response.status_code == 400

def test_missing_question():
    response = client.post("/ask", json={})
    assert response.status_code == 422