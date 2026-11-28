from fastapi.testclient import TestClient

from app.server import app


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_chat_endpoint():
    session_response = client.post("/sessions", json={"user_id": "tester"})
    session_id = session_response.json()["id"]

    response = client.post(
        f"/sessions/{session_id}/messages",
        json={"message": "calculate 2 + 2"},
    )

    assert response.status_code == 200
    assert "Result: 4" in response.json()["response"]
