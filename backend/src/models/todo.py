from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field, Relationship, Column, DateTime
import uuid


class TodoBase(SQLModel):
    title: str = Field(nullable=False, max_length=255)
    description: Optional[str] = Field(default=None)
    completed: bool = Field(default=False)


class Todo(TodoBase, table=True):
    """Todo model representing a task item owned by a specific user, containing title, optional description, completion status, and timestamps."""

    __tablename__ = "tasks"  # Match the specification naming

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="users.id", nullable=False)  # Update to match users table
    created_at: Optional[datetime] = Field(
        sa_column=Column(DateTime, default=datetime.now)
    )
    updated_at: Optional[datetime] = Field(
        sa_column=Column(DateTime, default=datetime.now, onupdate=datetime.now)
    )

    # Relationship to User
    user: Optional["User"] = Relationship(back_populates="tasks")


class TodoCreate(TodoBase):
    pass


class TodoRead(TodoBase):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime
    updated_at: datetime


class TodoUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None


# Import here to avoid circular imports
from .user import User  # noqa: E402, F401

# Update the relationship after both classes are defined
Todo.model_rebuild()