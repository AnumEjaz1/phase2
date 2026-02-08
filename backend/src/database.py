from sqlmodel import create_engine, Session
from .models.user import User
from .models.todo import Todo
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get database URL from environment variable
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")

# Create engine
engine = create_engine(DATABASE_URL)


def create_db_and_tables():
    """Create database tables for all models."""
    User.metadata.create_all(engine)
    Todo.metadata.create_all(engine)


def get_session():
    """Get database session."""
    with Session(engine) as session:
        yield session