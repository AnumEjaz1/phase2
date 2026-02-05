"""
Database Update Script
Drops old tables and creates new ones with correct names (users, tasks)
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.database import engine
from src.models.user import User
from src.models.todo import Todo
from sqlalchemy import inspect, text

def update_tables():
    """Drop old tables and create new ones with correct names."""
    print("Updating database tables with correct names...")

    # Get current tables
    inspector = inspect(engine)
    current_tables = inspector.get_table_names()

    print(f"Current tables: {current_tables}")

    # Create new metadata with correct table names
    from sqlalchemy import MetaData
    new_metadata = MetaData()

    # Reflect existing tables to drop them
    if 'todo' in current_tables or 'user' in current_tables:
        print("Dropping old tables...")

        # Create temporary metadata to drop existing tables
        temp_metadata = MetaData()
        from sqlalchemy import Table

        # Create temporary tables matching existing structure to drop them
        if 'user' in current_tables:
            user_table = Table('user', temp_metadata, autoload_with=engine)

        if 'todo' in current_tables:
            todo_table = Table('todo', temp_metadata, autoload_with=engine)

        # Drop the tables
        temp_metadata.drop_all(engine)
        print("Old tables dropped.")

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

    print("\nDatabase update complete!")

    # Show the structure of new tables
    for table_name in new_tables:
        print(f"\nStructure of '{table_name}' table:")
        columns = inspector.get_columns(table_name)
        for col in columns:
            pk_info = " (PK)" if col['primary_key'] else ""
            print(f"  - {col['name']}: {col['type']}{pk_info}")

if __name__ == "__main__":
    update_tables()