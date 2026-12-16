def test_user_login_not_exist(client):
    response = client.post(
        "/user/login",
        json={
            "email": "test@gmail.com",
            "password": "password123"
        }
    )

    assert response.status_code == 404

def test_user_login_wrong_password(client):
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
            "password": "12345678"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid Password"


def test_user_login_wrong_email(client):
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
            "email": "test@gmail.com",
            "password": "password"
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "User does not exist"