from fastapi import APIRouter, Depends, status, HTTPException
from app.models import UserRegistrationResponse, UserRegister
from app.database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import select, delete
from app.schemas import Users
from app.services.auth import hash_password

router = APIRouter()


# user registration
@router.post(
    "/register",
    response_model=UserRegistrationResponse,
    status_code=status.HTTP_201_CREATED,
)
def register_user(
    user_data: UserRegister,
    db: Session=Depends(get_db)
):
    existing = db.scalars(select(Users).where(Users.email==user_data.email)).first()
    
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User already exists. Try Logging in"
        )

    new_user = Users(
        name=user_data.name,
        email=user_data.email,
        password_hash=hash_password(user_data.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user