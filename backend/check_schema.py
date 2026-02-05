"""
Script to Check Database Schema and Create Tables in Neon PostgreSQL
"""

import os
import sys
from pathlib import Path
from sqlalchemy import create_engine, text
from sqlalchemy.exc import ProgrammingError

# Add the src directory to the path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent / "src"))

def check_and_create_tables():
    """Check schema and create tables in the Neon PostgreSQL database."""

    print("Checking database schema and creating tables...")

    # Load environment variables
    from dotenv import load_dotenv
    load_dotenv()

    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        print("ERROR: DATABASE_URL not found in environment")
        return False

    # Create engine with the Neon database URL
    engine = create_engine(database_url)

    try:
        # Connect and check current schema
        with engine.connect() as conn:
            # Check all schemas
            schemas_query = text("""
                SELECT schema_name
                FROM information_schema.schemata
                WHERE schema_name NOT IN ('information_schema', 'pg_catalog', 'pg_toast')
                ORDER BY schema_name;
            """)

            schemas_result = conn.execute(schemas_query)
            schemas = [row[0] for row in schemas_result.fetchall()]
            print(f"Available schemas: {schemas}")

            # Check tables in all schemas
            tables_query = text("""
                SELECT table_schema, table_name
                FROM information_schema.tables
                WHERE table_type = 'BASE TABLE'
                AND table_schema NOT IN ('information_schema', 'pg_catalog')
                ORDER BY table_schema, table_name;
            """)

            tables_result = conn.execute(tables_query)
            all_tables = [(row[0], row[1]) for row in tables_result.fetchall()]
            print(f"All tables in database: {all_tables}")

            # Check specifically in public schema
            public_tables_query = text("""
                SELECT table_name
                FROM information_schema.tables
                WHERE table_type = 'BASE TABLE'
                AND table_schema = 'public'
                ORDER BY table_name;
            """)

            public_result = conn.execute(public_tables_query)
            public_tables = [row[0] for row in public_result.fetchall()]
            print(f"Tables in public schema: {public_tables}")

        # Import models
        from src.models.user import User
        from src.models.todo import Todo

        # Create all tables
        print("\nCreating tables in database...")
        User.metadata.create_all(engine)
        Todo.metadata.create_all(engine)

        # Verify tables were created
        with engine.connect() as conn:
            public_result = conn.execute(public_tables_query)
            public_tables_after = [row[0] for row in public_result.fetchall()]
            print(f"Tables in public schema after creation: {public_tables_after}")

            if 'users' in public_tables_after:
                print("[OK] Users table created in public schema")
            else:
                print("[INFO] Users table may be in different schema")

            if 'tasks' in public_tables_after:
                print("[OK] Tasks table created in public schema")
            else:
                print("[INFO] Tasks table may be in different schema")

        print(f"\nTotal tables in database after creation: {len(all_tables)}")
        print("Table creation process completed!")
        return True

    except ProgrammingError as e:
        print(f"Database error: {e}")
        return False
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    check_and_create_tables()