from fastapi.testclient import TestClient
from test_main import app

# Testing home API from test_main.py

client = TestClient(app)

def test_home():

    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello Hussain"}

# Testing Add API from test_main.py

def test_add():

    response = client.get("/add?a=5&b=5")
    assert response.status_code == 200
    assert response.json() == {"result": 10}