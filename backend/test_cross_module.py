import os
import sys
from pathlib import Path
import uuid
from datetime import datetime, timedelta, timezone

# Add the backend/src directory to the path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent / "src"))

from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Import both token creation and verification functions
from src.services.auth import create_access_token as auth_create_token
from src.core.security import get_current_user_from_token
from fastapi.security import HTTPAuthorizationCredentials

print("Testing cross-module token compatibility...")

# Create a token using the auth module (like the signin does)
user_id = str(uuid.uuid4())
print(f"Test user ID: {user_id}")

token_data = {"sub": user_id}
token = auth_create_token(data=token_data)
print(f"Token created with auth module: {token[:50]}...")

# Now simulate how the security module would verify it
# This is similar to how get_current_user_from_token works
from jose import JWTError, jwt
from src.core.security import SECRET_KEY, ALGORITHM
from fastapi import HTTPException, status

try:
    # Simulate the credentials object that would come from HTTPBearer
    mock_credentials = HTTPAuthorizationCredentials(scheme="Bearer", credentials=token)
    
    # This is essentially what get_current_user_from_token does
    payload = jwt.decode(mock_credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
    print(f"Token decoded successfully: {payload}")
    
    # Check if user_id is in the payload
    decoded_user_id = payload.get("sub")
    print(f"Extracted user ID from token: {decoded_user_id}")
    
    if decoded_user_id == user_id:
        print("SUCCESS: Token created by auth module can be verified by security module!")
        print("The modules are compatible.")
    else:
        print("ERROR: User IDs don't match!")
        
except JWTError as e:
    print(f"ERROR: JWT verification failed: {e}")
except HTTPException as e:
    print(f"ERROR: HTTP Exception during verification: {e}")
except Exception as e:
    print(f"ERROR: General exception: {e}")