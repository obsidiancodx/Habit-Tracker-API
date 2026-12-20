from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
import jwt
from datetime import datetime, timedelta, timezone
from fastapi import Depends, HTTPException, status
from app.database import get_db
from app.models import Users
from sqlalchemy.orm import Session
from app.config import settings
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

# password Hashing
ph = PasswordHasher()

def hash_password(plaintext: str)-> str:
    hashed_password = ph.hash(plaintext)
    return hashed_password


# password match
def match_password(password: str, hashed_password: str)-> bool:
    try:
        ph.verify(hashed_password, password)
        return True
    except VerifyMismatchError:
        return False


# checking valid habit
def checking_valid_habit(habit, habit_name):
    if habit is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Habit with name {habit_name} not found"
        )
    

# JSON Token Genreration
SECRET_KEY = settings.JWT_SUPER_SECRET_KEY
ALGORITHM = "HS256"
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

security = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    token = credentials.credentials

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_email: str = payload.get("sub")

        if user_email is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid credentials"
            )

    except jwt.PyJWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

    user = db.query(Users).filter(
        Users.email == user_email
    ).first()

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return user