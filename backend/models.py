from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field
from sqlalchemy import Index
from pydantic import BaseModel, field_validator


# T018: Task model with required fields (id, title, description, completed, user_id, created_at, updated_at)
class Task(SQLModel, table=True):
    __table_args__ = (
        Index("idx_task_user_id", "user_id"),
        Index("idx_task_created_at", "created_at"),
        Index("idx_task_user_completed", "user_id", "completed"),
    )

    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(nullable=False, max_length=255)
    description: Optional[str] = Field(default=None, nullable=True, max_length=1000)
    completed: bool = Field(default=False)
    user_id: int = Field(nullable=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


# T019: Task API response model
class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool
    user_id: int
    created_at: datetime
    updated_at: datetime


# T020: Task creation request model
class TaskCreateRequest(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False

    @field_validator('title')
    @classmethod
    def validate_title(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('Task title is required')
        if len(v) > 255:
            raise ValueError('Task title must not exceed 255 characters')
        return v.strip()

    @field_validator('description')
    @classmethod
    def validate_description(cls, v):
        if v and len(v) > 1000:
            raise ValueError('Task description must not exceed 1000 characters')
        return v


# T021: Task update request model
class TaskUpdateRequest(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

    @field_validator('title')
    @classmethod
    def validate_title(cls, v):
        if v and len(v) > 255:
            raise ValueError('Task title must not exceed 255 characters')
        return v

    @field_validator('description')
    @classmethod
    def validate_description(cls, v):
        if v and len(v) > 1000:
            raise ValueError('Task description must not exceed 1000 characters')
        return v