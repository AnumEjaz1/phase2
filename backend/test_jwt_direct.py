import os
import sys
from pathlib import Path
import uuid
from datetime import datetime, timedelta, timezone

# Add the backend/src directory to the path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent / "src"))

from dotenv import load_dotenv
from jose import JWTError, jwt

# Load environment variables from .env file
load_dotenv()

# Import the same SECRET_KEY that the server uses
from src.core.security import SECRET_KEY, ALGORITHM, create_access_token, verify_token

print(f"SECRET_KEY: {repr(SECRET_KEY)}")
print(f"ALGORITHM: {ALGORITHM}")

# Test creating and verifying a token exactly like the server does
user_id = str(uuid.uuid4())
print(f"Test user ID: {user_id}")

# Create a token like the auth service does
token_data = {"sub": user_id}
token = create_access_token(data=token_data)
print(f"Created token: {token[:50]}...")

# Try to verify the token like the security module does
try:
    decoded_payload = verify_token(token)
    if decoded_payload:
        print(f"Token verified successfully: {decoded_payload}")
        print("SUCCESS: Token creation and verification work correctly!")
    else:
        print("FAILED: verify_token returned None")
except Exception as e:
    print(f"FAILED: Error during verification: {e}")

# Also try manual verification
try:
    decoded_manual = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    print(f"Manual decode successful: {decoded_manual}")
except JWTError as e:
    print(f"Manual decode failed: {e}")