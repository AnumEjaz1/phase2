"""
Script to Create Tables in Neon PostgreSQL Database
"""

import os
import sys
from pathlib import Path
from sqlalchemy import create_engine

# Add the src directory to the path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent / "src"))

def create_neon_tables():
    """Create tables in the Neon PostgreSQL database."""

    print("Creating tables in Neon PostgreSQL database...")

    # Load environment variables
    from dotenv import load_dotenv
    load_dotenv()

    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        print("ERROR: DATABASE_URL not found in environment")
        return False

    # Create engine with the Neon database URL
    engine = create_engine(database_url)

    # Import models
    from src.models.user import User
    from src.models.todo import Todo

    # Create all tables
    print("Creating Users table...")
    User.metadata.create_all(engine)
    print("✓ Users table created")

    print("Creating Tasks table...")
    Todo.metadata.create_all(engine)
    print("✓ Tasks table created")

    # Verify tables were created
    from sqlalchemy import inspect
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    print(f"\nTables in Neon database: {tables}")

    if 'users' in tables:
        print("✓ Users table confirmed in Neon database")
    else:
        print("✗ Users table missing in Neon database")

    if 'tasks' in tables:
        print("✓ Tasks table confirmed in Neon database")
    else:
        print("✗ Tasks table missing in Neon database")

    print("\nTable creation in Neon PostgreSQL completed successfully!")
    return True

if __name__ == "__main__":
    create_neon_tables()