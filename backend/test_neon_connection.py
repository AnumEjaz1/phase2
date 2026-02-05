"""
Test Script to Verify Neon PostgreSQL Connection
"""

import os
import sys
from pathlib import Path
from sqlalchemy import create_engine, inspect, text

# Add the src directory to the path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent / "src"))

def test_neon_connection():
    """Test connection to Neon PostgreSQL database."""

    # Get the database URL from environment or use the example one
    # NOTE: For security, we won't expose the actual credentials in the code
    # You would need to set up your .env file with the actual connection string

    print("Testing Neon PostgreSQL connection...")
    print("Note: This script checks if the database configuration is valid.")
    print("To run with actual Neon DB, create a .env file with your DATABASE_URL\n")

    # Check if .env file exists
    env_path = Path(__file__).parent / ".env"
    if env_path.exists():
        print("✓ .env file found")
        # Load environment variables
        from dotenv import load_dotenv
        load_dotenv()

        database_url = os.getenv("DATABASE_URL")
        if database_url:
            print("✓ DATABASE_URL found in environment")

            try:
                # Create engine with the database URL
                engine = create_engine(database_url)

                # Test the connection
                with engine.connect() as conn:
                    result = conn.execute(text("SELECT version();"))
                    version = result.fetchone()[0]
                    print(f"✓ Connected to database: {version}")

                    # Check tables
                    inspector = inspect(engine)
                    tables = inspector.get_table_names()
                    print(f"✓ Tables in database: {tables}")

                    # Verify our tables exist
                    if 'users' in tables:
                        print("✓ Users table exists")
                    else:
                        print("✗ Users table missing")

                    if 'tasks' in tables:
                        print("✓ Tasks table exists")
                    else:
                        print("✗ Tasks table missing")

                    print("\nNeon PostgreSQL connection test completed successfully!")
                    return True

            except Exception as e:
                print(f"✗ Connection failed: {e}")
                return False
        else:
            print("✗ DATABASE_URL not found in environment")
            print("Please create a .env file with your Neon database URL")
            return False
    else:
        print("✗ .env file not found")
        print("To connect to Neon PostgreSQL:")
        print("1. Create a .env file in the backend directory")
        print("2. Add your DATABASE_URL with the Neon connection string")
        print("3. Run this script again")
        return False

if __name__ == "__main__":
    test_neon_connection()