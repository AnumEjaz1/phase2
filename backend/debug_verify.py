"""
Debug script to simulate the exact verification scenario
"""
import uuid
import sys
from pathlib import Path
from unittest.mock import Mock

# Add the src directory to the path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.core.security import create_access_token, get_current_user_from_token
from src.api.deps import verify_user_id_match
from fastapi import HTTPException
from fastapi.security import HTTPBearer

# Simulate the exact scenario from the test
user_id = str(uuid.uuid4())
print(f"Created user ID: {user_id}")

# Create a token (this is what happens in auth router)
token_str = create_access_token({"sub": user_id})
print(f"Created token: {token_str[:50]}...")

# Simulate the request object with path params
mock_request = Mock()
mock_request.path_params = {'user_id': user_id}

# Simulate the token credentials
from fastapi.security.http import HTTPAuthorizationCredentials
credentials = HTTPAuthorizationCredentials(scheme="Bearer", credentials=token_str)

# Try to get current user from token (this is called by verify_user_id_match)
try:
    current_user = get_current_user_from_token(credentials)
    print(f"Current user from token: {current_user}")
    authenticated_user_id = current_user.get("sub")
    print(f"Authenticated user ID: {authenticated_user_id}")
    print(f"Requested user ID: {user_id}")
    print(f"Do they match? {authenticated_user_id == user_id}")
except HTTPException as e:
    print(f"Error getting current user: {e}")

# Now test the verify_user_id_match function
try:
    result = verify_user_id_match(mock_request)
    print(f"Verification result: {result}")
except HTTPException as e:
    print(f"Verification failed: {e}")