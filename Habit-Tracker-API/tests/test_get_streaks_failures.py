def test_get_streak_not_authenticated(authenticated_client, client):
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
            "completed_on": "2026-12-13"
        }
    )
    response = client.get(
        f"/habits/{habit_id}/streaks"
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"