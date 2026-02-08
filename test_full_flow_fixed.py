import requests
import json
from datetime import datetime
import os
from dotenv import load_dotenv
import sys
from pathlib import Path

# Load environment from backend directory
backend_dir = Path(__file__).parent / "backend"
load_dotenv(backend_dir / ".env")

# Define the base URL
base_url = "http://localhost:8000/api"

# Create a unique email for this test
timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
test_email = f"testuser_{timestamp}@example.com"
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

if response.status_code == 200:
    auth_result = response.json()
    token = auth_result['access_token']
    print(f"Token received: {token[:30]}...")
else:
    print(f"Signin failed: {response.text}")
    exit()

# Step 3: Use the token to create a new todo
print("\nStep 3: Creating a new todo...")
headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

todo_data = {
    "title": "My First Task",
    "description": "This is my first task",
    "is_completed": False
}

response = requests.post(f"{base_url}/users/{user_id}/todos", headers=headers, json=todo_data)
print(f"Create todo status: {response.status_code}")
print(f"Response: {response.text}")

if response.status_code == 201:
    print("Task created successfully!")
    created_todo = response.json()
    print(f"Created Todo ID: {created_todo.get('id')}")
    print(f"Title: {created_todo.get('title')}")
    print(f"Description: {created_todo.get('description')}")
else:
    print("Failed to create task")
    
# Step 4: Get all todos to verify
print("\nStep 4: Retrieving all todos...")
response = requests.get(f"{base_url}/users/{user_id}/todos", headers=headers)
print(f"Get todos status: {response.status_code}")
if response.status_code == 200:
    todos = response.json()
    print(f"Number of todos: {len(todos)}")
    for todo in todos:
        print(f"- {todo.get('title')}: {todo.get('description')}")
else:
    print(f"Failed to get todos: {response.text}")