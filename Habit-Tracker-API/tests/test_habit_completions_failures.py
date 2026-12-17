def test_habit_completion_not_authenticated(client, authenticated_client):
    response = authenticated_client.post(
        "/habits/",
        json={
            "name": "Reading",
            "description": "Read 10 pages daily",
            "frequency": "daily"
        }
    )
    habit_id = response.json()["id"]
    response = client.post(
        f"/habits/{habit_id}/completions",
        json={
            "completed_on": "2026-12-12"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"


def test_habit_completion_no_completion_date(client, authenticated_client):
    response = authenticated_client.post(
        "/habits/",
        json={
            "name": "Reading",
            "description": "Read 10 pages daily",
            "frequency": "daily"
        }
    )
    habit_id = response.json()["id"]
    response = authenticated_client.post(
        f"/habits/{habit_id}/completions",
        json={
            "completed_on": ""
        }
    )

    assert response.status_code == 422


def test_habit_completion_duplicate_date(client, authenticated_client):
    response = authenticated_client.post(
            "/habits/",
            json={
                "name": "Reading",
                "description": "Read 10 pages daily",
                "frequency": "daily"
        }
    )
    habit_id = response.json()["id"]
    response = authenticated_client.post(
            f"/habits/{habit_id}/completions",
            json={
                "completed_on": "2026-12-12"
        }
    )
    response = authenticated_client.post(
            f"/habits/{habit_id}/completions",
            json={
                "completed_on": "2026-12-12"
        }
    )

    assert response.status_code == 409
    assert response.json()["detail"] == "This habit has already been marked as completed for this date."