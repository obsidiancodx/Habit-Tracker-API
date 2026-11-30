
from fastapi import FastAPI, Depends, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine, get_db
from app.models import User, Habits
from app.schemas import HabitCreate, HabitResponse
from app.routers import habits, auth, users

app = FastAPI(title="Habit Tracker API")

app.include_router(
    habits.router,
    prefix="/habits",
    tags=["Habits"]
)


# very first endpoint checking status of app
@app.get("/health")
def health_check():
    return {"status": "ok"}

# welcoming ! Also a checking endpoint
@app.get("/")
def welcome_user():
    return "Welcome here! Ready to track your Habits"
















