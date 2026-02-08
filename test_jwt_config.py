import os
import sys
from pathlib import Path

# Add the backend/src directory to the path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent / "backend" / "src"))

# Import the JWT modules
from jose import JWTError, jwt
from datetime import datetime, timedelta, timezone
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv(dotenv_path="../backend/.env")

# Get the secret key from environment
SECRET_KEY = os.getenv("JWT_SECRET_KEY", "your-super-secret-key-min-32-chars")
ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")

print(f"SECRET_KEY from environment: {SECRET_KEY}")
print(f"ALGORITHM: {ALGORITHM}")

# Test creating and verifying a token
data = {"sub": "test-user-id", "exp": datetime.now(timezone.utc) + timedelta(minutes=30)}
token = jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)
print(f"\nCreated token: {token}")

# Now try to decode it
try:
    decoded = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    print(f"Decoded successfully: {decoded}")
except JWTError as e:
    print(f"Error decoding: {e}")