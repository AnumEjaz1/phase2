import requests
import json
from datetime import datetime

# Define the base URL - try both localhost and 127.0.0.1
base_urls = [
    "http://localhost:8000/api",
    "http://127.0.0.1:8000/api",
    "http://0.0.0.0:8000/api"
]

for i, base_url in enumerate(base_urls):
    print(f"\n--- Trying base URL {i+1}: {base_url} ---")
    
    # Create a unique email for this test
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    test_email = f"test{i}_{timestamp}@example.com"
    password = "password123"

    print(f"Creating new user with email: {test_email}")

    # Step 1: Register a new user
    print("\nStep 1: Registering a new user...")
    signup_data = {
        "email": test_email,
        "password": password
    }

    try:
        response = requests.post(f"{base_url}/auth/signup", json=signup_data)
        print(f"Signup Status: {response.status_code}")

        if response.status_code == 201:
            user_info = response.json()
            print(f"User created successfully: {user_info['email']}")
            user_id = user_info['id']
            print(f"User ID: {user_id}")
        else:
            print(f"Signup failed: {response.text}")
            continue  # Try next URL
    except Exception as e:
        print(f"Connection error during signup: {e}")
        continue  # Try next URL

    # Step 2: Sign in to get JWT token
    print("\nStep 2: Signing in to get JWT token...")
    signin_data = {
        "email": test_email,
        "password": password
    }

    try:
        response = requests.post(f"{base_url}/auth/signin", json=signin_data)
        print(f"Signin Status: {response.status_code}")

        if response.status_code == 200:
            auth_result = response.json()
            token = auth_result['access_token']
            print(f"Token received: {token[:30]}...")
        else:
            print(f"Signin failed: {response.text}")
            continue  # Try next URL
    except Exception as e:
        print(f"Connection error during signin: {e}")
        continue  # Try next URL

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

    try:
        response = requests.post(f"{base_url}/users/{user_id}/todos", headers=headers, json=todo_data)
        print(f"Create todo status: {response.status_code}")
        print(f"Response: {response.text}")

        if response.status_code == 201:
            print("Task created successfully!")
            created_todo = response.json()
            print(f"Created Todo ID: {created_todo.get('id')}")
            print(f"Title: {created_todo.get('title')}")
            print(f"Description: {created_todo.get('description')}")
            
            # Success! Break the loop
            break
        else:
            print("Failed to create task")
    except Exception as e:
        print(f"Connection error during todo creation: {e}")
        continue  # Try next URL
        
    # If we reach here, try the next URL