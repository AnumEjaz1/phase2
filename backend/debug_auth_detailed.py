import requests
import json
from datetime import datetime

# Define the base URL
base_url = "http://localhost:8000/api"

# Create a unique email for this test
timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
test_email = f"test_{timestamp}@example.com"
password = "password123"

print(f"Creating new user with email: {test_email}")

# Step 1: Register a new user
print("\nStep 1: Registering a new user...")
signup_data = {
    "email": test_email,
    "password": password
}

response = requests.post(f"{base_url}/auth/signup", json=signup_data)
print(f"Signup Status: {response.status_code}")
print(f"Signup Response: {response.text}")

if response.status_code == 201:
    user_info = response.json()
    print(f"User created successfully: {user_info['email']}")
    user_id = user_info['id']
    print(f"User ID: {user_id}")
else:
    print(f"Signup failed: {response.text}")
    exit()

# Step 2: Sign in to get JWT token
print("\nStep 2: Signing in to get JWT token...")
signin_data = {
    "email": test_email,
    "password": password
}

response = requests.post(f"{base_url}/auth/signin", json=signin_data)
print(f"Signin Status: {response.status_code}")
print(f"Signin Response: {response.text}")

if response.status_code == 200:
    auth_result = response.json()
    token = auth_result['access_token']
    print(f"Token received: {token[:50]}...")
else:
    print(f"Signin failed: {response.text}")
    exit()

# Step 3: Debug the token by trying to decode it manually
print("\nStep 3: Debugging the token...")
import base64
from jose import jwt
import os
from dotenv import load_dotenv

# Load the same secret key the server uses
load_dotenv()
secret_key = os.getenv("JWT_SECRET_KEY", "your-super-secret-key-min-32-chars")
algorithm = os.getenv("JWT_ALGORITHM", "HS256")

try:
    decoded = jwt.decode(token, secret_key, algorithms=[algorithm])
    print(f"Token decoded successfully: {decoded}")
    print(f"Expected user ID: {user_id}")
    print(f"Token user ID: {decoded.get('sub')}")
    print(f"IDs match: {user_id == decoded.get('sub')}")
except Exception as e:
    print(f"Token decode error: {e}")

# Step 4: Use the token to create a new todo with detailed debugging
print("\nStep 4: Creating a new todo with detailed debugging...")
headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

print(f"Sending request with headers: {headers}")

todo_data = {
    "title": "My First Task",
    "description": "This is my first task",
    "is_completed": False
}

response = requests.post(f"{base_url}/users/{user_id}/todos", headers=headers, json=todo_data)
print(f"Create todo status: {response.status_code}")
print(f"Response: {response.text}")
print(f"Response headers: {response.headers}")

if response.status_code == 201:
    print("Task created successfully!")
    created_todo = response.json()
    print(f"Created Todo ID: {created_todo.get('id')}")
else:
    print("Failed to create task")
    
# Step 5: Try with a slightly different approach - maybe the user_id format
print(f"\nStep 5: Trying with the raw token to see if it's a format issue...")
# Let's try to see if the UUID format is causing issues
print(f"User ID from signup: {user_id}")
print(f"User ID from token: {decoded.get('sub') if 'decoded' in locals() else 'N/A'}")