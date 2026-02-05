"""
Database Verification Script
Checks what tables were created in the Neon PostgreSQL database
"""

import os
import sys
from pathlib import Path

# Add the src directory to the path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.database import engine

def check_tables():
    """Check what tables exist in the database."""
    print("Checking database tables...")

    # Get list of tables from the database
    from sqlalchemy import inspect
    inspector = inspect(engine)
    tables = inspector.get_table_names()

    print(f"Tables in database: {tables}")

    if 'users' in tables:
        print("- Users table: exists ✓")
    else:
        print("- Users table: missing ✗")

    if 'todos' in tables:  # Note: the table is called 'todos' not 'tasks'
        print("- Todos table: exists ✓")
        print("  Note: The 'todos' table is the same as 'tasks' in the specification")
    else:
        print("- Todos table: missing ✗")

    # Show the structure of each table if they exist
    for table_name in tables:
        print(f"\nStructure of '{table_name}' table:")
        columns = inspector.get_columns(table_name)
        for col in columns:
            print(f"  - {col['name']}: {col['type']} {'(PK)' if col['primary_key'] else ''} {'(FK)' if 'foreign_keys' in col and col['foreign_keys'] else ''}")

if __name__ == "__main__":
    check_tables()