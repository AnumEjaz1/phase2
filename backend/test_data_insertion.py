"""
Script to Test Data Insertion in Neon PostgreSQL Database
"""

import os
import sys
from pathlib import Path
from sqlalchemy import create_engine
import uuid
from datetime import datetime

# Add the src directory to the path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent / "src"))

def test_data_insertion():
    """Test inserting data into the Neon PostgreSQL database."""

    print("Testing data insertion in Neon PostgreSQL database...")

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

    try:
        # Create a sample user
        print("\nInserting sample data...")

        with engine.connect() as conn:
            from sqlalchemy.orm import sessionmaker
            Session = sessionmaker(bind=engine)
            session = Session()

            # Create a sample user
            sample_user = User(
                id=uuid.uuid4(),
                email="test@example.com",
                password_hash="$2b$12$dummy_hash_for_testing_purposes_only",
                created_at=datetime.now(),
                updated_at=datetime.now()
            )

            session.add(sample_user)
            session.commit()
            print(f"[OK] Sample user created with ID: {sample_user.id}")

            # Create a sample task for the user
            sample_task = Todo(
                id=uuid.uuid4(),
                user_id=sample_user.id,
                title="Sample Task",
                description="This is a sample task to verify database connectivity",
                completed=False,
                created_at=datetime.now(),
                updated_at=datetime.now()
            )

            session.add(sample_task)
            session.commit()
            print(f"[OK] Sample task created with ID: {sample_task.id}")

            # Verify the data was inserted by querying
            from sqlalchemy import select

            # Count users
            user_count = session.execute(select(User)).fetchall()
            print(f"[INFO] Total users in database: {len(user_count)}")

            # Count tasks
            task_count = session.execute(select(Todo)).fetchall()
            print(f"[INFO] Total tasks in database: {len(task_count)}")

            # Get the actual user data
            users = session.execute(select(User).limit(5)).fetchall()
            print(f"[INFO] Users found: {len(users)}")

            # Get the actual task data
            tasks = session.execute(select(Todo).limit(5)).fetchall()
            print(f"[INFO] Tasks found: {len(tasks)}")

            session.close()

        print("\nData insertion test completed successfully!")
        print("The database tables exist and are ready to store data.")
        return True

    except Exception as e:
        print(f"Error during data insertion: {e}")
        return False

if __name__ == "__main__":
    test_data_insertion()