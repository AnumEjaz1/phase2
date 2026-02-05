"""
Simple Test Script to Verify Neon PostgreSQL Connection
"""

import os
import sys
from pathlib import Path
from sqlalchemy import create_engine, inspect, text

# Add the src directory to the path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent / "src"))

def simple_test():
    """Simple test of Neon PostgreSQL connection."""

    print("Testing Neon PostgreSQL connection...")
    print("Note: This script checks if the database configuration is valid.")
    print("To run with actual Neon DB, create a .env file with your DATABASE_URL\n")

    # Check if .env file exists
    env_path = Path(__file__).parent / ".env"
    if env_path.exists():
        print("ENV FILE FOUND: .env file exists")

        # Load environment variables
        from dotenv import load_dotenv
        load_dotenv()

        database_url = os.getenv("DATABASE_URL")
        if database_url:
            print("DATABASE CONFIG: DATABASE_URL found in environment")

            # Show the database URL (but mask sensitive parts for security)
            masked_url = database_url.replace('npg_DvK9zmlpF8Hr', '***MASKED***')
            print(f"DATABASE URL: {masked_url}")

            try:
                # Create engine with the database URL
                engine = create_engine(database_url)

                # Test the connection
                with engine.connect() as conn:
                    result = conn.execute(text("SELECT version();"))
                    version = result.fetchone()[0]
                    print(f"CONNECTION SUCCESS: Connected to database")
                    print(f"VERSION INFO: {version[:50]}...")  # Truncate long version string

                    # Check tables
                    inspector = inspect(engine)
                    tables = inspector.get_table_names()
                    print(f"TABLES IN DB: {tables}")

                    # Verify our tables exist
                    if 'users' in tables:
                        print("TABLE STATUS: Users table exists")
                    else:
                        print("TABLE STATUS: Users table missing")

                    if 'tasks' in tables:
                        print("TABLE STATUS: Tasks table exists")
                    else:
                        print("TABLE STATUS: Tasks table missing")

                    print("\nNeon PostgreSQL connection test completed!")
                    return True

            except Exception as e:
                print(f"CONNECTION FAILED: {e}")
                return False
        else:
            print("CONFIG ISSUE: DATABASE_URL not found in environment")
            print("Please check your .env file")
            return False
    else:
        print("FILE MISSING: .env file not found")
        print("Please create a .env file with your Neon database URL")
        return False

if __name__ == "__main__":
    simple_test()