def test_habit_completion(authenticated_client):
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
    assert response.status_code == 201
    assert response.json()["id"] == habit_id
    assert response.json()["completed_on"] == "2026-12-12"