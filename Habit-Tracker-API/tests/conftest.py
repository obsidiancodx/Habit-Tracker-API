
import os
import pytest

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL
from sqlalchemy.orm import sessionmaker

from starlette.testclient import TestClient as TestClient

from app.app import app
from app.database import Base, get_db

# Import all models so SQLAlchemy registers their tables
from app.models import Users, Habits, HabitCompletion


load_dotenv()

# Separate test database connection
test_database_url = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("TEST_DB_NAME")
)

test_engine = create_engine(test_database_url)

TestingSessionLocal = sessionmaker(
    bind=test_engine,
    autoflush=False,
    autocommit=False
)


@pytest.fixture
def db_session():

    # Create tables before each test
    Base.metadata.create_all(bind=test_engine)

    db = TestingSessionLocal()

    yield db

    # Cleanup after each test
    db.close()
    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def client(db_session):

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.pop(get_db, None)


@pytest.fixture
def authenticated_client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as auth_client:
        auth_client.post(
            "/users/register",
            json={
                "name": "Peter",
                "email": "peter@kmail.com",
                "password": "password",
            },
        )

        response = auth_client.post(
            "/users/login",
            json={
                "email": "peter@kmail.com",
                "password": "password",
            },
        )

        token = response.json()["access_token"]
        auth_client.headers.update({"Authorization": f"Bearer {token}"})

        yield auth_client

    app.dependency_overrides.pop(get_db, None)

'''
@pytest.fixture
def authenticated_client(client):
    client.post(
        "/users/register",
        json={
            "name": "Peter",
            "email": "peter@kmail.com",
            "password": "password"
        }
    )

    response = client.post(
        "/users/login",
        json={
            "email": "peter@kmail.com",
            "password": "password"
        }
    )

    token = response.json()["access_token"]

    client.headers.update({
        "Authorization": f"Bearer {token}"
    })

    return client

    '''