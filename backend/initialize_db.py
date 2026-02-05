"""
Database Initialization Script
Creates the required tables in the Neon PostgreSQL database
"""

import os
import sys
from pathlib import Path

# Add the src directory to the path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.database import engine
from src.models.user import User
from src.models.todo import Todo

def create_tables():
    """Create all database tables based on the SQLModel models."""
    print("Initializing database tables...")

    # Create all tables
    User.metadata.create_all(engine)
    Todo.metadata.create_all(engine)

    print("Database tables created successfully!")
    print("- Users table")
    print("- Tasks table")
    print("\nDatabase initialization complete!")

if __name__ == "__main__":
    create_tables()