def test_register_user_whitespace_name(client):
    response = client.post(
        "/users/register",
        json={
            "name": "     ",
            "email": "test@gmail.com",
            "password": "password123"
        }
    )

    assert response.status_code == 422


def test_register_user_empty_name(client):
    response = client.post(
        "/users/register",
        json={
            "name": "",
            "email": "test@gmail.com",
            "password": "password123"
        }
    )

    assert response.status_code == 422


def test_register_user_empty_email(client):
    response = client.post(
        "/users/register",
        json={
            "name": "clara",
            "email": "",
            "password": "password123"
        }
    )

    assert response.status_code == 422


def test_register_user_empty_password(client):
    response = client.post(
        "/users/register",
        json={
            "name": "clara",
            "email": "test@gmail.com",
            "password": ""
        }
    )

    assert response.status_code == 422


def test_register_user_duplicate(client):
    response = client.post(
        "/users/register",
        json={
            "name": "clara",
            "email": "test@gmail.com",
            "password": "password123"
        }
    )
    response = client.post(
        "/users/register",
        json={
            "name": "clara",
            "email": "test@gmail.com",
            "password": "password123"
        }
    )

    assert response.status_code == 409