"""
Direct API test to debug the authentication issue
"""
import requests
import uuid

# Base URL for the API
BASE_URL = "http://localhost:8000/api"

# Create a user
user_email = f"testuser_{uuid.uuid4()}@example.com"
user_password = "testpassword123"

print(f"Creating user: {user_email}")

# Step 1: Create User
print("\n1. Creating user...")
signup_data = {
    "email": user_email,
    "password": user_password
}

try:
    signup_response = requests.post(f"{BASE_URL}/auth/signup", json=signup_data)
    print(f"   Status Code: {signup_response.status_code}")

    if signup_response.status_code == 201:
        user_data = signup_response.json()
        user_id = user_data['id']
        print(f"   User created successfully: {user_data['email']}")
        print(f"   User ID: {user_id}")
    else:
        print(f"   Error: {signup_response.json()}")
        exit(1)
except Exception as e:
    print(f"   Exception during user creation: {e}")
    exit(1)

# Step 2: Login
print("\n2. Logging in...")
signin_data = {
    "email": user_email,
    "password": user_password
}

try:
    signin_response = requests.post(f"{BASE_URL}/auth/signin", json=signin_data)
    print(f"   Status Code: {signin_response.status_code}")

    if signin_response.status_code == 200:
        auth_data = signin_response.json()
        token = auth_data.get('access_token')

        if token:
            print(f"   Token received: {token[:30]}...")
        else:
            print("   Error: No token received")
            exit(1)
    else:
        print(f"   Error: {signin_response.json()}")
        exit(1)
except Exception as e:
    print(f"   Exception during login: {e}")
    exit(1)

# Prepare headers
headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

print(f"\nHeaders being sent: {headers}")

# Step 3: Create a todo (with detailed debugging)
print("\n3. Creating a todo...")
todo_data = {
    "title": "Test Todo",
    "description": "This is a test todo",
    "completed": False
}

try:
    print(f"Making request to: {BASE_URL}/users/{user_id}/todos")
    print(f"With headers: {headers}")
    print(f"With data: {todo_data}")
    
    create_todo_response = requests.post(f"{BASE_URL}/users/{user_id}/todos", json=todo_data, headers=headers)
    print(f"   Status Code: {create_todo_response.status_code}")

    if create_todo_response.status_code == 201:
        todo = create_todo_response.json()
        todo_id = todo['id']
        print(f"   Todo created: {todo['title']}")
        print(f"   Todo ID: {todo_id}")
    else:
        print(f"   Response body: {create_todo_response.text}")
        print(f"   Error: {create_todo_response.json()}")
        
except Exception as e:
    print(f"   Exception during todo creation: {e}")

print("\nTest completed.")