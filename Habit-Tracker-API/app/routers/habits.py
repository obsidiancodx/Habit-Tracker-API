from app.schemas import HabitResponse, HabitCreate, HabitUpdate, HabitCompletionCreate, HabitCompletionResponse
from sqlalchemy.orm import Session

from app.database import get_db
from fastapi import APIRouter, Depends, HTTPException, status

from app.models import User, Habits, HabitCompletion
from sqlalchemy import select, delete

from sqlalchemy.exc import IntegrityError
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

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Habit with id {habit_id} does not exist."
        )
    
    return result


# Updating a habit Partially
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

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Habit with id {habit_id} does not exist."
        )
    update_data = habit_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(result, key, value)

    db.commit()
    db.refresh(result)

    return result


# Deleting Habit by ID.
@router.delete(
    "/{habit_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_habit(
    habit_id: int,
    db: Session=Depends(get_db)
):
    result = db.get(Habits, habit_id)

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Habit with id {habit_id} not found."
        )
    db.delete(result)
    db.commit()


# Deleting Habit by Name.
@router.delete(
    "",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_habit_by_name(
    name: str,
    db: Session=Depends(get_db)
):
    result = db.scalars(select(Habits).where(Habits.name==name)).all()

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Habit with name {name} does not exist"
        )

    if len(result) > 1:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Multiple habits with name '{name}'. Try Deleting using id instead." 
        )

    db.delete(result[0])
    db.commit()


@router.post(
    "/{habit_id}/completions",
    response_model=HabitCompletionResponse,
    status_code=status.HTTP_201_CREATED
)
def habit_completion(
    habit_id: int,
    habit_data: HabitCompletionCreate,
    db: Session=Depends(get_db)
):
    try:
        result = db.scalars(select(Habits).where(Habits.id==habit_id)).first()

        if result is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Habit with id {habit_id} not found."
            )
        habit_logged = HabitCompletion(**habit_data.model_dump(), habit_id=habit_id)

        db.add(habit_logged)
        db.commit()
        db.refresh(habit_logged)

        return habit_logged
    
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"This habit has already been marked as completed for this date."
        )
@router.get(
    "/{habit_id}/completions",
    response_model=list[HabitCompletionResponse],
    status_code=status.HTTP_200_OK
)
def get_habit_history(
    habit_id: int,
    db: Session=Depends(get_db)
):
    result = db.scalars(select(Habits).where(Habits.id==habit_id)).first()

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Habit with id {habit_id} not found."
        )

    logs = db.scalars(select(HabitCompletion).where(HabitCompletion.habit_id==habit_id)).all()

    if not logs:
        raise HTTPException(
            status_code=status.HTTP_200_OK,
            detail=f"Not sufficient data to show with habit id {habit_id}",
        )
        return []

    return logs