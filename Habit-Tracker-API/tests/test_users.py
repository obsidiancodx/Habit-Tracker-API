def test_register_user(client):
    response = client.post(
        "/users/register",
        json={
            "name": "Rahul",
            "email": "rahul@gmail.com",
            "password": "password"
        }
    )

    assert response.status_code == 201
    assert isinstance(response.json()["id"], int)
    assert response.json()["name"] == "Rahul"
    assert response.json()["email"] == "rahul@gmail.com"


def test_login_user(client):
    client.post(
        "/users/register",
        json={
            "name": "Rahul",
            "email": "rahul@gmail.com",
            "password": "password"
        }
    )

    response = client.post(
        "/users/login",
        json={
            "email": "rahul@gmail.com",
            "password": "password"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"