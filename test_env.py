import os
from dotenv import load_dotenv
import sys
from pathlib import Path

# Add the src directory to the path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent / "backend/src"))

# Load environment variables
load_dotenv()
load_dotenv("backend/.env")  # Explicitly load the .env file

print("DATABASE_URL from environment:", os.getenv("DATABASE_URL"))
print("JWT_SECRET_KEY from environment:", os.getenv("JWT_SECRET_KEY"))