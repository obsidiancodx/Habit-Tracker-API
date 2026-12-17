from app.schemas import HabitResponse, HabitCreate, HabitUpdate, HabitCompletionCreate, HabitCompletionResponse
from sqlalchemy.orm import Session

from app.database import get_db
from fastapi import APIRouter, Depends, HTTPException, status

from app.models import Habits, HabitCompletion, Users
from sqlalchemy import select, delete

from sqlalchemy.exc import IntegrityError
from typing import Optional


from app.services.streaks import calculate_current_streak, calculate_longest_streak
from app.services.auth import get_current_user, checking_valid_habit

router = APIRouter()

    
# Adding a new Habit
@router.post(
    "/",
    response_model=HabitResponse,
    status_code=status.HTTP_201_CREATED
)
def create_habit(
    habit_data: HabitCreate,
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user)
):
    habit_exist = db.scalars(select(Habits).where(Habits.user_id==current_user.id, Habits.name==habit_data.name)).first()
    
    if habit_exist:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Habit already exist"
            )
    
    new_habit = Habits(user_id=current_user.id, **habit_data.model_dump())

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
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user)
):
    habit = db.scalars(select(Habits).where(Habits.user_id==current_user.id)).all()
    return habit

# Getting habit
@router.get(
    "/{habit_name}",
    response_model=HabitResponse,
    status_code=status.HTTP_200_OK,
)
def get_habit_by_name(
    habit_name: str,
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user)

):
    habit = db.scalars(select(Habits).where(Habits.name==habit_name, Habits.user_id==current_user.id)).first()

    checking_valid_habit(habit, habit_name)

    return habit


# Updating a habit Partially
@router.patch(
    "/update/{habit_name}",
    response_model=HabitResponse,
    status_code= status.HTTP_200_OK
)
def update_habit(
    habit_name: str,
    habit_data: HabitUpdate,
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user)
    
):
    habit = db.scalars(select(Habits).where(Habits.name==habit_name, Habits.user_id==current_user.id)).first()

    checking_valid_habit(habit, habit_name)

    update_data = habit_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(habit, key, value)

    db.commit()
    db.refresh(habit)

    return habit

'''
# Deleting Habit by ID.
@router.delete(
    "/{habit_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_habit(
    habit_id: int,
    db: Session=Depends(get_db)
):
    habit = db.get(Habits, habit_id)
   
    checking_valid_habit(habit, habit_id)

    db.delete(habit)
    db.commit()
'''


# Deleting Habit by Name.
@router.delete(
    "/delete/{habit_name}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_habit_by_name(
    habit_name: str,
    db: Session=Depends(get_db),
    current_user: Users = Depends(get_current_user)
):
    habit = db.scalar(select(Habits).where(Habits.name==habit_name, Habits.user_id==current_user.id))

    if habit is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Habit with name {habit_name} does not exist"
        )

    db.delete(habit)
    db.commit()


# habit completion
@router.post(
    "/{habit_id}/completions",
    response_model=HabitCompletionResponse,
    status_code=status.HTTP_201_CREATED
)
def habit_completion(
    habit_id: int,
    habit_data: HabitCompletionCreate,
    db: Session=Depends(get_db),
    current_user: Users = Depends(get_current_user)
):
    try:
        habit = db.scalars(select(Habits).where(Habits.id==habit_id, Habits.user_id==current_user.id)).first()

        checking_valid_habit(habit, habit_id)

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


# getting an habit completion history by id
@router.get(
    "/{habit_id}/completions",
    response_model=list[HabitCompletionResponse],
    status_code=status.HTTP_200_OK
)
def get_habit_history(
    habit_id: int,
    db: Session=Depends(get_db),
    current_user: Users = Depends(get_current_user)
):
    habit = db.scalars(select(Habits).where(Habits.id==habit_id, Habits.user_id==current_user.id)).first()

    checking_valid_habit(habit, habit_id)

    logs = db.scalars(select(HabitCompletion).where(HabitCompletion.habit_id==habit_id)).all()

    if not logs:
        raise HTTPException(
            status_code=status.HTTP_200_OK,
            detail=f"Not sufficient data to show with habit id {habit_id}",
        )
        return []

    return logs


# calculation and returning streak of a Habit by id
@router.get(
    "/{habit_id}/streaks",
    status_code=status.HTTP_200_OK
)
def get_current_streak(
    habit_id: int,
    db: Session=Depends(get_db),
    current_user: Users=Depends(get_current_user)
):
    habit = db.scalars(select(Habits).where(Habits.id==habit_id, Habits.user_id==current_user.id)).first()

    checking_valid_habit(habit, habit_id)

    completed_dates = db.scalars(select(HabitCompletion.completed_on).where(HabitCompletion.habit_id==habit_id)).all()

    result = calculate_current_streak(completed_dates)
    return f"Current Streak: {result} days."


# getting longest streak of a Habit by id
@router.get(
    "/{habit_id}/longest-streak",
    status_code=status.HTTP_200_OK
)
def get_longest_streak(
    habit_id: int,
    db: Session=Depends(get_db),
    current_user: Users=Depends(get_current_user)
):
    habit = db.scalars(select(Habits).where(Habits.id==habit_id, Habits.user_id==current_user.id)).first()

    checking_valid_habit(habit, habit_id)

    completed_dates = db.scalars(select(HabitCompletion.completed_on).where(HabitCompletion.habit_id==habit_id)).all()

    result = calculate_longest_streak(completed_dates)
    return f"Longest streak for {habit.name} is {result} days"