from fastapi import APIRouter, Depends, status, HTTPException
from app.schemas import UserRegistrationResponse, UserRegister, LoginRequest
from app.database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import select, delete
from app.models import Users
from app.services.auth import hash_password, match_password, create_access_token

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


# login user
@router.post(
    "/login",
    status_code=status.HTTP_200_OK
)
def login_user(
    user_data: LoginRequest,
    db: Session=Depends(get_db)
):
    user = db.scalars(select(Users).where(Users.email==user_data.email)).first()
    

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User does not exist."
        )


    if(match_password(user_data.password, user.password_hash)):
        status_code=status.HTTP_200_OK,
        access_token = create_access_token(data={"sub": user.email})
        return {"access_token": access_token, "token_type": "bearer"}
    else:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Password"
        )