import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/todo_chatbot")

# OpenAI configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Neon DB configuration (if different from standard PostgreSQL)
NEON_DB_URL = os.getenv("NEON_DB_URL", DATABASE_URL)