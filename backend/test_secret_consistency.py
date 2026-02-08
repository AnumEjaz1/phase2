import os
import sys
from pathlib import Path

# Add the backend/src directory to the path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent / "src"))

from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Import both SECRET_KEYs
from src.services.auth import SECRET_KEY as AUTH_SECRET_KEY, ALGORITHM as AUTH_ALGORITHM
from src.core.security import SECRET_KEY as SECURITY_SECRET_KEY, ALGORITHM as SECURITY_ALGORITHM

print("Auth module SECRET_KEY:", repr(AUTH_SECRET_KEY))
print("Security module SECRET_KEY:", repr(SECURITY_SECRET_KEY))
print("Auth module ALGORITHM:", repr(AUTH_ALGORITHM))
print("Security module ALGORITHM:", repr(SECURITY_ALGORITHM))

print("Secret keys match:", AUTH_SECRET_KEY == SECURITY_SECRET_KEY)
print("Algorithms match:", AUTH_ALGORITHM == SECURITY_ALGORITHM)