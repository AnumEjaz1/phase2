"""
Debug script to test the authentication flow
"""
import uuid
import sys
from pathlib import Path

# Add the src directory to the path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.core.security import create_access_token, verify_token, get_current_user_from_token
from src.services.auth import create_access_token as service_create_token
from fastapi.security import HTTPBearer
from fastapi import HTTPException
import os
from jose import JWTError, jwt

# Test with a sample user ID
user_id = str(uuid.uuid4())
print(f"User ID: {user_id}")

# Create token using core module
token_core = create_access_token({"sub": user_id})
print(f"Token (core): {token_core[:50]}...")

# Create token using service module
token_service = service_create_token({"sub": user_id})
print(f"Token (service): {token_service[:50]}...")

# Verify tokens
payload_core = verify_token(token_core)
if payload_core:
    print(f"Verified payload (core): {payload_core}")
else:
    print("Failed to verify token (core)")

# Check secret keys
SECRET_KEY_CORE = os.getenv("JWT_SECRET_KEY", "your-super-secret-key-min-32-chars")
SECRET_KEY_SERVICE = os.getenv("JWT_SECRET_KEY", "your-super-secret-key-min-32-chars")

print(f"Secret key (core): {SECRET_KEY_CORE}")
print(f"Secret key (service): {SECRET_KEY_SERVICE}")
print(f"Secret keys match: {SECRET_KEY_CORE == SECRET_KEY_SERVICE}")

# Test decoding manually
try:
    decoded_core = jwt.decode(token_core, SECRET_KEY_CORE, algorithms=["HS256"])
    print(f"Manual decode (core): {decoded_core}")
except Exception as e:
    print(f"Manual decode failed (core): {e}")

try:
    decoded_service = jwt.decode(token_service, SECRET_KEY_SERVICE, algorithms=["HS256"])
    print(f"Manual decode (service): {decoded_service}")
except Exception as e:
    print(f"Manual decode failed (service): {e}")