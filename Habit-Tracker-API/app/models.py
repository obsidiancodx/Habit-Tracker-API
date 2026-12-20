from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime, date
from sqlalchemy import DateTime, func, Date, String, ForeignKey, UniqueConstraint

from app.database import Base


class Users(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(100), nullable=False)

    email: Mapped[str] = mapped_column(String(255), nullable=False)

    password_hash: Mapped[str] =  mapped_column(String(255), nullable=False)


class Habits(Base):
    __tablename__ = "habits"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))

    description: Mapped[str | None] = mapped_column(String(200), default=None, nullable=True)
    frequency: Mapped[str] = mapped_column(String(100))

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"),nullable=False)


class HabitCompletion(Base):
    __tablename__ = "habits_completions"

    id: Mapped[int] = mapped_column(primary_key=True)
    
    habit_id: Mapped[int] = mapped_column(
        ForeignKey("habits.id"),
        nullable=False
    )
    completed_on: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )
    completed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )


    __table_args__ = (
        UniqueConstraint("habit_id", completed_on),
    )