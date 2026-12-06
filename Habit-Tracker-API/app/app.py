
from fastapi import FastAPI, Depends, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine, get_db
from app.models import Users, Habits
from app.schemas import HabitCreate, HabitResponse
from app.routers import habits, users
from app.services import auth

app = FastAPI(title="Habit Tracker API")

app.include_router(
    habits.router,
    prefix="/habits",
    tags=["Habits"]
)

app.include_router(
    users.router,
    prefix="/users",
    tags=["Users"]
)


# very first endpoint, checking status of app
@app.get("/health")
def health_check():
    return {"status": "ok"}

# welcoming ! Also a checking endpoint
@app.get("/")
def welcome_user():
    return "Welcome here! Ready to track your Habits"
















