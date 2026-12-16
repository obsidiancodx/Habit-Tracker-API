def test_habit_create_not_authenticated(client):
    response = client.post(
        "/habits/",
        json={
            "name": "Reading",
            "description": "Nothing special",
            "frequency": "daily"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"


def test_habit_create_empty_name(authenticated_client):
    response = authenticated_client.post(
        "/habits/",
        json={
            "name": "",
            "description": "Nothing special",
            "frequency": "daily"
        }
    )
    
    assert response.status_code == 422


def test_habit_duplicate(authenticated_client):
    response = authenticated_client.post(
            "/habits/",
            json={
                "name": "coding",
                "description": "Nothing special",
                "frequency": "daily"
            }
        )

    response = authenticated_client.post(
            "/habits/",
            json={
                "name": "coding",
                "description": "Nothing special",
                "frequency": "daily"
            }
        )

    assert response.status_code == 409
    assert response.json()["detail"] == "Habit already exist"