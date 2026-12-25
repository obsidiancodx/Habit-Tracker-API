# Habit Tracker API

A RESTful backend API for managing personal habits, tracking daily completions, and monitoring consistency through streaks.

Built using **Python, FastAPI, PostgreSQL, and SQLAlchemy**, with JWT-based authentication and secure password hashing.

## 🚀 Live Demo

| Resource | Link |
|---|---|
| Live API | [Habit Tracker API](https://habit-tracker-api-bca2.onrender.com) |
| Interactive API Documentation | [Swagger UI](https://habit-tracker-api-bca2.onrender.com/docs) |
| Health Check | [API Health](https://habit-tracker-api-bca2.onrender.com/health) |

## ✨ Features

- User registration and login
- Secure password hashing using Argon2
- JWT-based authentication
- Create, retrieve, update, and delete habits
- User-specific habit management
- Duplicate habit name prevention during creation
- Daily habit completion tracking
- Completion history
- Current and longest streak calculations
- PostgreSQL database integration
- Database migrations using Alembic
- Health check with database connectivity verification
- Automated testing with pytest

## 🛠️ Technology Stack

| Purpose | Technology |
|---|---|
| Programming Language | Python |
| Web Framework | FastAPI |
| ASGI Server | Uvicorn |
| Database | PostgreSQL |
| ORM | SQLAlchemy 2 |
| Database Driver | Psycopg 3 |
| Database Migrations | Alembic |
| Data Validation | Pydantic |
| Configuration Management | Pydantic Settings |
| Authentication | PyJWT (HS256) |
| Password Hashing | Argon2 |
| Testing | Pytest, Starlette TestClient, HTTPX |
| Application Hosting | Render |
| Database Hosting | Neon |

Exact dependency versions are maintained in `requirements.txt`.

## 📁 Project Structure

```text
Habit-Tracker-API/
│
├── Habit-Tracker-API/
│   ├── app/
│   │   ├── app.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── routers/
│   │   │   ├── users.py
│   │   │   └── habits.py
│   │   └── services/
│   │       ├── auth.py
│   │       └── streaks.py
│   │
│   ├── alembic/
│   ├── tests/
│   ├── alembic.ini
│   ├── requirements.txt
│   └── .env.example
│
└── README.md
```

### Database Structure

The application uses three main tables:

| Table | Purpose |
|---|---|
| `users` | Stores user information and password hashes |
| `habits` | Stores habits belonging to individual users |
| `habits_completions` | Stores daily habit completion records |

Relationships:

- One user can own multiple habits.
- Each habit belongs to one user.
- Each habit can have multiple completion records.
- A habit cannot have multiple completion records for the same date.

## 💻 Local Installation

### Prerequisites

Make sure you have installed:

- Git
- Python 3.12 or later
- PostgreSQL

### 1. Clone the repository

```bash
git clone https://github.com/obsidiancodx/Habit-Tracker-API.git
```

Navigate to the application directory:

```bash
cd Habit-Tracker-API/Habit-Tracker-API
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows (PowerShell):**

```powershell
venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy the example environment file:

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

**Linux / macOS:**

```bash
cp .env.example .env
```

Update the values in `.env` with your local PostgreSQL credentials and application configuration.

See [Environment Variables](#-environment-variables) below.

### 5. Set up the database

Create your PostgreSQL databases and configure the credentials in `.env`.

See [PostgreSQL Setup](#-postgresql-setup).

### 6. Run database migrations

```bash
alembic upgrade head
```

### 7. Start the application

```bash
uvicorn app.app:app --reload
```

The API will be available at:

- API: `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/docs`
- Health Check: `http://127.0.0.1:8000/health`

## 🔐 Environment Variables

The application uses Pydantic Settings to load configuration from environment variables.

| Variable | Required | Description |
|---|---|---|
| `DB_USER` | Yes | PostgreSQL username |
| `DB_PASSWORD` | Yes | PostgreSQL password |
| `DB_HOST` | Yes | PostgreSQL hostname |
| `DB_PORT` | Yes | PostgreSQL port (usually `5432`) |
| `DB_NAME` | Yes | Main application database |
| `TEST_DB_NAME` | Yes | Separate database used for testing |
| `JWT_SUPER_SECRET_KEY` | Yes | Secret key used to sign JWT tokens |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | No | Token expiration time (default: `30`) |
| `DEBUG` | No | Debug configuration (default: `False`) |

Generate a secure secret key using:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

**Important:**

- Never commit your `.env` file.
- Never expose database passwords or JWT secret keys.
- Use separate credentials and databases for development, testing, and production.
- Database connections are configured to require SSL.

## 🐘 PostgreSQL Setup

Create two separate databases:

1. `habit_tracker` — Main application database.
2. `habit_tracker_test` — Testing database.

Open the PostgreSQL terminal (`psql`) and execute:

```sql
CREATE USER habit_user WITH PASSWORD '<your-password>';

CREATE DATABASE habit_tracker OWNER habit_user;

CREATE DATABASE habit_tracker_test OWNER habit_user;
```

Configure the corresponding credentials in your `.env` file.

**SSL requirement:** The application currently connects using `sslmode=require`. Ensure your local PostgreSQL server supports SSL before starting the application.

## 🗃️ Database Migrations

The project uses Alembic to manage database schema changes.

Apply all available migrations:

```bash
alembic upgrade head
```

Useful Alembic commands:

| Command | Purpose |
|---|---|
| `alembic current` | Display the current database revision |
| `alembic history` | Display migration history |
| `alembic upgrade head` | Apply all pending migrations |
| `alembic downgrade -1` | Roll back one migration |
| `alembic revision --autogenerate -m "message"` | Generate a migration from model changes |

**Important:** Always review autogenerated migrations before applying them. Database downgrades can result in data loss.

## 🔑 Authentication

The API uses JWT Bearer Authentication.

### Authentication Workflow

1. Register a new account using `POST /users/register`.
2. Log in using `POST /users/login`.
3. Receive an access token.
4. Include the token in the Authorization header when accessing protected endpoints.

Authorization header:

```text
Authorization: Bearer <your-access-token>
```

In Swagger UI:

1. Open `/docs`.
2. Click the **Authorize** button.
3. Paste your access token.
4. Authorize the session.

You only need to paste the token itself, not the word `Bearer`.

Passwords are hashed using Argon2 before being stored in the database.

### Registration Requirements

| Field | Validation |
|---|---|
| `name` | Minimum 2 characters |
| `email` | Must be a valid email address |
| `password` | Minimum 8 characters |

## 📡 API Endpoints

### General Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | API and database health status |

### User Endpoints

| Method | Endpoint | Authentication | Description |
|---|---|---|---|
| POST | `/users/register` | Not required | Register a new user |
| POST | `/users/login` | Not required | Authenticate and receive a JWT |

### Habit Endpoints

All habit endpoints require authentication.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/habits/` | Create a habit |
| GET | `/habits/` | Retrieve all your habits |
| GET | `/habits/{habit_name}` | Retrieve a specific habit |
| PATCH | `/habits/update/{habit_name}` | Update a habit |
| DELETE | `/habits/delete/{habit_name}` | Delete a habit |
| POST | `/habits/{habit_id}/completions` | Record a habit completion |
| GET | `/habits/{habit_id}/completions` | Retrieve completion history |
| GET | `/habits/{habit_id}/streaks` | Calculate current streak |
| GET | `/habits/{habit_id}/longest-streak` | Calculate longest streak |

### Example: Create a Habit

Endpoint:

```text
POST /habits/
```

Request body:

```json
{
  "name": "Reading",
  "description": "Read 10 pages every day",
  "frequency": "daily"
}
```

### Example: Record a Completion

Endpoint:

```text
POST /habits/{habit_id}/completions
```

Request body:

```json
{
  "completed_on": "2026-12-25"
}
```

The completion date must follow the `YYYY-MM-DD` format.

A second completion for the same habit and date is rejected.

### Streak Calculation

The API provides two streak-related endpoints:

- **Current streak:** Calculates consecutive completion days ending today, or yesterday if today has not yet been completed.
- **Longest streak:** Calculates the longest consecutive completion period recorded for a habit.

The current streak calculation uses the server's date.

## 🧪 Testing

The project uses pytest for automated testing.

Before running tests:

1. Start PostgreSQL.
2. Configure your `.env` file.
3. Create the separate test database.
4. Activate your virtual environment.
5. Install project dependencies.

Run the test suite:

```bash
pytest -v
```

**Important:** The test fixtures create and drop application tables in `TEST_DB_NAME`. Never configure this variable to point to a database containing important data.

Database migrations are not required for the test database because the test fixtures create the tables.

The test suite covers user registration, authentication, habit operations, completion tracking, streak calculations, and health checks.

## ☁️ Production Deployment

The API is deployed using:

- **Application Hosting:** Render
- **PostgreSQL Hosting:** Neon

### Render Configuration

| Setting | Value |
|---|---|
| Root Directory | `Habit-Tracker-API` |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `uvicorn app.app:app --host 0.0.0.0 --port $PORT` |
| Health Check Path | `/health` |

### Neon Database

Neon provides the hosted PostgreSQL database used by the production API.

The production database connection uses SSL and environment variables configured in Render.

### Deployment Workflow

When making changes to the application:

1. Update the code locally.
2. Run the relevant tests.
3. Commit your changes to Git.
4. Push the changes to GitHub.
5. Render detects the new commit and deploys the updated application.
6. Check the deployment logs and health endpoint.

When database models change, create and review an Alembic migration. Apply the migration to the production database before relying on the changed schema.

**Never commit production credentials or database connection secrets to GitHub.**

## ⚠️ Important Notes

- Habit ownership is enforced through the authenticated user.
- Habit frequency is stored as information and does not determine streak calculations.
- Completion dates are recorded separately from habit creation.
- The test database must remain separate from production data.
- The production database should be backed up before significant schema changes.

## 👨‍💻 Author

**Shibam Mandal**

GitHub: [@obsidiancodx](https://github.com/obsidiancodx)

---

*Built as a backend engineering project to explore REST API development, authentication, relational databases, database migrations, automated testing, and cloud deployment.*