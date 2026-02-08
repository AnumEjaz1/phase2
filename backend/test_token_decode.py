"""
Test the token decoding directly
"""
import uuid
import sys
from pathlib import Path

# Add the src directory to the path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.core.security import create_access_token, get_current_user_from_token
from fastapi.security import HTTPBearer
from fastapi import HTTPException

# Create a test token
user_id = str(uuid.uuid4())
print(f"User ID: {user_id}")

token = create_access_token({"sub": user_id})
print(f"Created token: {token[:50]}...")

# Test decoding the token directly
try:
    payload = get_current_user_from_token(token)  # Pass the token string directly
    print(f"Decoded payload: {payload}")
    print("SUCCESS: Token decoded correctly")
except HTTPException as e:
    print(f"FAILED: {e}")

# Also test with the HTTPBearer mechanism
oauth2_scheme = HTTPBearer()
# This is harder to test without the full FastAPI context, but the direct test should work