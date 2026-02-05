"""
Simple Database Update Script
Drops old tables and creates new ones with correct names (users, tasks)
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.database import engine, create_db_and_tables
from src.models.user import User
from src.models.todo import Todo
from sqlalchemy import inspect

def simple_update():
    """Drop and recreate tables with correct names."""
    print("Updating database tables with correct names...")

    # Get current tables
    inspector = inspect(engine)
    current_tables = inspector.get_table_names()

    print(f"Current tables: {current_tables}")

    # Drop all tables
    print("Dropping all existing tables...")
    from sqlalchemy import text

    with engine.connect() as conn:
        trans = conn.begin()
        # Drop the tables without CASCADE (for SQLite compatibility)
        try:
            conn.execute(text("DROP TABLE IF EXISTS todo"))
        except:
            pass
        try:
            conn.execute(text("DROP TABLE IF EXISTS user"))
        except:
            pass
        trans.commit()

    print("Creating new tables with correct names...")

    # Now create the new tables using the updated models
    # The models now have __tablename__ specified
    User.metadata.create_all(engine)
    Todo.metadata.create_all(engine)

    # Verify new tables
    new_tables = inspector.get_table_names()
    print(f"New tables: {new_tables}")

    if 'users' in new_tables:
        print("SUCCESS: Users table created")
    else:
        print("ERROR: Users table creation failed")

    if 'tasks' in new_tables:
        print("SUCCESS: Tasks table created")
    else:
        print("ERROR: Tasks table creation failed")

    print("\nDatabase update complete!")

    # Show the structure of new tables
    for table_name in new_tables:
        print(f"\nStructure of '{table_name}' table:")
        columns = inspector.get_columns(table_name)
        for col in columns:
            pk_info = " (PK)" if col['primary_key'] else ""
            print(f"  - {col['name']}: {col['type']}{pk_info}")

if __name__ == "__main__":
    simple_update()