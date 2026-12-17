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


# getting All Habits Negetive Testing

def test_get_all_habits_not_authenticated(client):
    response = client.get(
        "/habits/"
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"

# getting habit by name negetive testing 

def test_get_habit_by_name_not_authenticated(client):
    response = client.get(
        "/habits/{habit_name}"
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"


def test_get_habit_by_name_habit_not_exist(authenticated_client):
    response = authenticated_client.get(
        "/habits/football"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Habit with name football not found"


# Habit Update Negetive Testing


def test_habit_update_no_name(authenticated_client):
    response = authenticated_client.post(
        "/habits/",
        json={
            "name": "Reading",
            "description": "Read 10 pages daily",
            "frequency": "daily"
        }
    )
    habit_name = response.json()["name"]
    habit_id = response.json()["id"]

    response = authenticated_client.patch(
        f"/habits/update/{habit_name}",
        json={
            "name": "",
            "description": "Read 10 pages daily",
            "frequency": "daily"
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == ""
    assert response.json()["id"] == habit_id
    assert response.json()["description"] == "Read 10 pages daily"
    assert response.json()["frequency"] == "daily"


def test_habit_update_no_description(authenticated_client):
    response = authenticated_client.post(
        "/habits/",
        json={
            "name": "Reading",
            "description": "Read 10 pages daily",
            "frequency": "daily"
        }
    )
    habit_name = response.json()["name"]
    habit_id = response.json()["id"]

    response = authenticated_client.patch(
        f"/habits/update/{habit_name}",
        json={
            "name": "Reading",
            "description": "",
            "frequency": "daily"
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Reading"
    assert response.json()["id"] == habit_id
    assert response.json()["description"] == ""
    assert response.json()["frequency"] == "daily"


def test_habit_update_no_frequency(authenticated_client):
    response = authenticated_client.post(
        "/habits/",
        json={
            "name": "Reading",
            "description": "Read 10 pages daily",
            "frequency": "daily"
        }
    )
    habit_name = response.json()["name"]
    habit_id = response.json()["id"]

    response = authenticated_client.patch(
        f"/habits/update/{habit_name}",
        json={
            "name": "Reading",
            "description": "Read 10 pages daily",
            "frequency": ""
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Reading"
    assert response.json()["id"] == habit_id
    assert response.json()["description"] == "Read 10 pages daily"
    assert response.json()["frequency"] == ""


# Deleting Habit Negetivce Testing


def test_habit_delete_not_authenticated(client):
    response = client.delete(
        "/habits/delete/football"
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"


def test_habit_delete_not_exist(authenticated_client):
    response = authenticated_client.delete(
        "/habits/delete/football"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Habit with name football does not exist"