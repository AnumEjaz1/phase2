import requests
import json
from datetime import datetime

# Define the base URL
base_url = "http://localhost:8000/api"

# Create a unique email for this test
timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
test_email = f"chatuser_{timestamp}@example.com"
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

# Step 3: Test the chat functionality
print("\nStep 3: Testing chat functionality...")
headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

chat_data = {
    "message": "Hello, how are you today?",
}

response = requests.post(f"{base_url}/users/{user_id}/chat", headers=headers, json=chat_data)
print(f"Chat status: {response.status_code}")
print(f"Chat response: {response.text}")

if response.status_code == 200:
    chat_result = response.json()
    print(f"Chat response: {chat_result['response']}")
else:
    print("Chat failed")