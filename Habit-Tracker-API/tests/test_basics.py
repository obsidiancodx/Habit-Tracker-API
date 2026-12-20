
def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
    "status": "ok",
    "database": "connected"
    }


def test_welcome_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == "Welcome here! Ready to track your Habits"
