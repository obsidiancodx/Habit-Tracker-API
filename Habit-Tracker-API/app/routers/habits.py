from app.schemas import HabitResponse, HabitCreate, HabitUpdate
from sqlalchemy.orm import Session

from app.database import get_db
from fastapi import APIRouter, Depends, HTTPException, status

from app.models import User, Habits
from sqlalchemy import select


from typing import Optional

router = APIRouter()

# Adding a new Habit
@router.post(
    "/",
    response_model=HabitResponse,
    status_code=status.HTTP_201_CREATED
)
def create_habit(
    habit_data: HabitCreate,
    db: Session = Depends(get_db)
):
    new_habit = Habits(**habit_data.model_dump())

    db.add(new_habit)
    db.commit()
    db.refresh(new_habit)

    return new_habit


# Getting all the habits
@router.get(
        "/",
        response_model=list[HabitResponse],
        status_code=status.HTTP_200_OK
)
def get_habits(
    db: Session = Depends(get_db)
):
    result = db.scalars(select(Habits)).all()
    return result

# Getting habit by id
@router.get(
    "/{habit_id}",
    response_model=HabitResponse,
    status_code=status.HTTP_200_OK
)
def get_habit_by_id(habit_id: int,
                    db: Session = Depends(get_db)

):
    result = db.scalars(select(Habits).where(Habits.id==habit_id)).first()

    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Habit with id = {habit_id} does not exist."
        )
    
    return result

@router.patch(
    "/{habit_id}",
    response_model=HabitResponse,
    status_code= status.HTTP_200_OK
)
def update_habit(
    habit_id: int,
    habit_data: HabitUpdate,
    db: Session = Depends(get_db)
):
    result = db.scalars(select(Habits).where(Habits.id==habit_id)).first()

    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Habit with {habit_id} does not exist"
        )
    update_data = habit_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(result, key, value)

    db.commit()
    db.refresh(result)

    return result