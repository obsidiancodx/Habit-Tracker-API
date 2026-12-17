def test_register(client):
    response = client.post(
        "/users/register",
        json={
            "name": "testuser",
            "email": "testmail@mail.com",
            "password": "test1234"
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "testuser"
    assert response.json()["email"] == "testmail@mail.com"


def test_login(client):
    response = client.post(
        "/users/register",
        json={
            "name": "testuser",
            "email": "testmail@mail.com",
            "password": "test1234"
        }
    )
    response = client.post(
        "/users/login",
        json={
            "email": "testmail@mail.com",
            "password": "test1234"
        }
    )

    assert response.status_code == 200