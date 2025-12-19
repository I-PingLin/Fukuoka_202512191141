from fastapi.testclient import TestClient
from app.main import app
from app.models.database import init_db

# Ensure DB is initialized for tests
init_db()

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "Welcome" in response.json()["message"]

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_ai_chat():
    response = client.post("/ai/chat?query=What is Tron Future?")
    assert response.status_code == 200
    assert "response" in response.json()
    assert "Tron Future" in response.json()["response"]

def test_ai_recommendations():
    response = client.get("/ai/recommendations?pref1=1&pref2=0&pref3=1")
    assert response.status_code == 200
    assert "recommendations" in response.json()
    assert len(response.json()["recommendations"]) > 0
    # Check if scores are sorted
    scores = [r["score"] for r in response.json()["recommendations"]]
    assert scores == sorted(scores, reverse=True)

def test_ai_forecast():
    response = client.get("/ai/forecast")
    assert response.status_code == 200
    assert "forecast" in response.json()
    assert "predicted_price" in response.json()["forecast"]
