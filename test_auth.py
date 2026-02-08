import sys
import os
sys.path.insert(0, os.path.join(os.getcwd(), 'backend'))

from backend.src.services.auth import authenticate_user
from backend.src.database import get_session

def test_auth():
    try:
        print("Testing authentication service...")
        session = next(get_session())
        user = authenticate_user(session, "anumejaz2015@gmail.com", "securepassword123")
        print(f"User found: {user}")
        session.close()
    except Exception as e:
        print(f"Error in authentication: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_auth()