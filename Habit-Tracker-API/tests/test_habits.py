def test_create_habit(authenticated_client):
    response = authenticated_client.post(
        "/habits/",
        json={
            "name": "Reading",
            "description": "Read 10 pages daily",
            "frequency": "daily"
        }
    )

    assert response.status_code == 201
    assert isinstance(response.json()["id"], int)
    assert response.json()["name"] == "Reading"
    assert response.json()["description"] == "Read 10 pages daily"
    assert response.json()["frequency"] == "daily"
    assert isinstance(response.json()["created_at"], str)


def test_get_all_habits(authenticated_client):
    authenticated_client.post(
        "/habits/",
        json={
            "name": "Reading",
            "description": "Read 10 pages daily",
            "frequency": "daily"
        }
    )
    authenticated_client.post(
        "/habits/",
        json={
            "name": "coding",
            "description": "Building Habit Tracker API",
            "frequency": "daily"
        }
    )
    response = authenticated_client.get("/habits/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) == 2


def test_get_habit_by_id(authenticated_client):
    response = authenticated_client.post(
        "/habits/",
        json={
            "name": "Reading",
            "description": "Read 10 pages daily",
            "frequency": "daily"
        }
    )
    habit_name = response.json()["name"]

    response = authenticated_client.get(
        f"/habits/{habit_name}"
        )

    assert response.status_code == 200
    assert isinstance(response.json()["id"], int)
    assert response.json()["name"] == "Reading"
    assert response.json()["description"] == "Read 10 pages daily"
    assert response.json()["frequency"] == "daily"
    assert isinstance(response.json()["created_at"], str)


def test_update_habit(authenticated_client):
    response = authenticated_client.post(
        "/habits/",
        json={
            "name": "Reading",
            "description": "Read 10 pages daily",
            "frequency": "daily"
        }
    )
    habit_name = response.json()["name"]

    response = authenticated_client.patch(
        f"/habits/update/{habit_name}",
        json={
            "name": "cricket",
            "description": "playing",
            "frequency": "twice a week"
        }
    )

    assert isinstance(response.json()["id"], int)
    assert response.json()["name"] == "cricket"
    assert response.json()["description"] == "playing"
    assert response.json()["frequency"] == "twice a week"
    assert isinstance(response.json()["created_at"], str)


def test_delete_habit(authenticated_client):
    response = authenticated_client.post(
        "/habits/",
        json={
            "name": "Reading",
            "description": "Read 10 pages daily",
            "frequency": "daily"
        }
    )
    habit_name = response.json()["name"]

    response = authenticated_client.delete(
        f"/habits/delete/{habit_name}"
    )

    assert response.status_code == 204