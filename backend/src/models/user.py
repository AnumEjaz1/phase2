from datetime import datetime
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship, Column, DateTime
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
import uuid


class UserBase(SQLModel):
    email: str = Field(unique=True, nullable=False, max_length=255)


class User(UserBase, table=True):
    """User model representing an individual account with unique email, secure password hash, and account metadata."""

    __tablename__ = "users"  # Match the specification naming

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    password_hash: str = Field(nullable=False)
    created_at: Optional[datetime] = Field(
        sa_column=Column(DateTime, default=datetime.now)
    )
    updated_at: Optional[datetime] = Field(
        sa_column=Column(DateTime, default=datetime.now, onupdate=datetime.now)
    )

    # Relationship to Tasks (changed from Todos to match specification)
    tasks: List["Todo"] = Relationship(back_populates="user")


class UserCreate(UserBase):
    password: str


class UserRead(UserBase):
    id: uuid.UUID
    created_at: datetime


class UserUpdate(SQLModel):
    email: Optional[str] = None
    password: Optional[str] = None