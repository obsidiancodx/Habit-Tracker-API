def test_register_no_name(client):
    response = client.post(
        "/users/register",
        json={
            "name": "",
            "email": "testmail@mail.com",
            "password": "test1234"
        }
    )

    assert response.status_code == 422


def test_register_no_email(client):
    response = client.post(
        "/users/register",
        json={
            "name": "testuser",
            "email": "",
            "password": "test1234"
        }
    )

    assert response.status_code == 422


def test_register_no_password(client):
    response = client.post(
        "/users/register",
        json={
            "name": "testuser",
            "email": "testmail@mail.com",
            "password": ""
        }
    )

    assert response.status_code == 422


def test_register_whitespaces_in_name(client):
    response = client.post(
        "/users/register",
        json={
            "name": "test user",
            "email": "testmail@mail.com",
            "password": "test1234"
        }
    )

    assert response.status_code == 201


# Login Failures

def test_login_user_not_exist(client):
    response = client.post(
        "/users/login",
        json={
            "name": "test user",
            "email": "testmail@mail.com",
            "password": "test1234"
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "User does not exist"

def test_login_no_email(client):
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
            "email": "",
            "password": "test1234"
        }
    )

    assert response.status_code == 422

def test_login_no_password(client):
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
            "password": ""
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid Password"


def test_login_wrong_password(client):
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
            "password": "12345678"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid Password"