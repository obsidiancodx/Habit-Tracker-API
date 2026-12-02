from pydantic import BaseModel, ConfigDict
from pydantic import BaseModel
from typing import Optional
from datetime import datetime, date

class HabitCreate(BaseModel):
    name: str
    description: Optional[str] = None
    frequency: str


class HabitResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    frequency: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class HabitUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    frequency: Optional[str] = None


class HabitCompletionCreate(BaseModel):
    completed_on: date | None = None

class HabitCompletionResponse(BaseModel):
    id: int
    habit_id: int
    completed_on: date
    completed_at: datetime