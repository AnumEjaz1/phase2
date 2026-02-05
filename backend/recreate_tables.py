"""
Database Recreation Script
Drops old tables and creates new ones with correct names (users, tasks)
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.database import engine
from src.models.user import User
from src.models.todo import Todo
from sqlalchemy import inspect, text

def recreate_tables():
    """Drop old tables and create new ones with correct names."""
    print("Recreating database tables with correct names...")

    # Get current tables
    inspector = inspect(engine)
    current_tables = inspector.get_table_names()

    print(f"Current tables: {current_tables}")

    # Drop existing tables
    print("Dropping old tables...")
    with engine.connect() as conn:
        trans = conn.begin()
        # Drop foreign key constraints first
        conn.execute(text("DROP TABLE IF EXISTS todo CASCADE"))
        conn.execute(text("DROP TABLE IF EXISTS user CASCADE"))
        trans.commit()

    print("Creating new tables with correct names...")

    # Create the new tables with correct names
    User.metadata.create_all(engine)
    Todo.metadata.create_all(engine)

    # Verify new tables
    new_tables = inspector.get_table_names()
    print(f"New tables: {new_tables}")

    if 'users' in new_tables:
        print("✓ Users table created successfully")
    else:
        print("✗ Users table creation failed")

    if 'tasks' in new_tables:
        print("✓ Tasks table created successfully")
    else:
        print("✗ Tasks table creation failed")

    print("\nDatabase recreation complete!")

    # Show the structure of new tables
    for table_name in new_tables:
        print(f"\nStructure of '{table_name}' table:")
        columns = inspector.get_columns(table_name)
        for col in columns:
            pk_info = " (PK)" if col['primary_key'] else ""
            print(f"  - {col['name']}: {col['type']}{pk_info}")

if __name__ == "__main__":
    recreate_tables()