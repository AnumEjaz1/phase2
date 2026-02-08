#!/usr/bin/env python3
"""Debug script to test the signup process"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from backend.src.models.user import UserCreate
from backend.src.services.auth import register_user
from backend.src.database import get_session

def test_signup():
    print("Testing signup process...")
    
    # Create a user creation object
    user_data = UserCreate(email="debug@test.com", password="test123")
    print(f"User data: {user_data}")
    
    # Get a session
    session_gen = get_session()
    session = next(session_gen)
    
    try:
        print("Attempting to register user...")
        result = register_user(session, user_data)
        print(f"Registration successful: {result}")
    except Exception as e:
        print(f"Registration failed: {e}")
        import traceback
        traceback.print_exc()
    finally:
        session.close()

if __name__ == "__main__":
    test_signup()