def test_habit_completion_history_no_logs(authenticated_client):
    response = authenticated_client.post(
        "/habits/",
        json={
            "name": "Reading",
            "description": "Read 10 pages daily",
            "frequency": "daily"
        }
    )
    habit_id = response.json()["id"]

    response = authenticated_client.get(
        f"/habits/{habit_id}/completions"
    )

    assert response.status_code == 200
    assert response.json()["detail"] == f"Not sufficient data to show with habit id {habit_id}"


def test_habit_completion_history_not_authenticated(authenticated_client, client):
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
    response = client.get(
        f"/habits/{habit_id}/completions"
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"