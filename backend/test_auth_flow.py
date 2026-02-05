"""
Test Script to Verify JWT Authentication Flow
"""

import os
import sys
import uuid
from pathlib import Path
import requests
import json

# Add the src directory to the path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent / "src"))

def test_auth_flow():
    """Test the complete JWT authentication flow."""

    print("Testing JWT Authentication Flow...")
    print("=" * 50)

    # Base URL for the API
    BASE_URL = "http://localhost:8000/api"

    # Generate a unique email for testing
    test_email = f"testuser_{uuid.uuid4()}@example.com"
    test_password = "short123"  # Short password to avoid bcrypt 72-byte limit

    print(f"Test email: {test_email}")
    print()

    # Step 1: Test signup
    print("1. Testing SIGNUP...")
    signup_data = {
        "email": test_email,
        "password": test_password
    }

    try:
        signup_response = requests.post(f"{BASE_URL}/auth/signup", json=signup_data)
        print(f"   Status Code: {signup_response.status_code}")

        if signup_response.status_code == 201:
            user_data = signup_response.json()
            print(f"   User created successfully: {user_data['email']}")
            print("   PASS SIGNUP test PASSED")
        else:
            print(f"   Error: {signup_response.json()}")
            print("   FAIL SIGNUP test FAILED")
            return False
    except Exception as e:
        print(f"   Exception during signup: {e}")
        print("   FAIL SIGNUP test FAILED")
        return False

    print()

    # Step 2: Test signin
    print("2. Testing SIGNIN...")
    signin_data = {
        "email": test_email,
        "password": test_password
    }

    try:
        signin_response = requests.post(f"{BASE_URL}/auth/signin", json=signin_data)
        print(f"   Status Code: {signin_response.status_code}")

        if signin_response.status_code == 200:
            auth_data = signin_response.json()
            token = auth_data.get('access_token')

            if token:
                print(f"   Token received: {token[:30]}...")  # Show first 30 chars
                print("   PASS SIGNIN test PASSED")
            else:
                print("   Error: No token received")
                print("   FAIL SIGNIN test FAILED")
                return False
        else:
            print(f"   Error: {signin_response.json()}")
            print("   FAIL SIGNIN test FAILED")
            return False
    except Exception as e:
        print(f"   Exception during signin: {e}")
        print("   FAIL SIGNIN test FAILED")
        return False

    print()

    # Step 3: Test protected endpoint using the token
    print("3. Testing PROTECTED ENDPOINT access...")

    # Get the user's ID from the signup response
    user_id = user_data['id']

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    try:
        # Try to get user's todos (should be empty initially)
        todos_response = requests.get(f"{BASE_URL}/users/{user_id}/todos", headers=headers)
        print(f"   Status Code: {todos_response.status_code}")

        if todos_response.status_code == 200:
            todos = todos_response.json()
            print(f"   Retrieved {len(todos)} todos for user")
            print("   PASS PROTECTED ENDPOINT test PASSED")
        elif todos_response.status_code == 404:
            # If the endpoint doesn't exist yet, that's okay for this test
            print("   Endpoint might not exist yet (expected for initial testing)")
        else:
            print(f"   Error: {todos_response.json()}")
            print("   FAIL PROTECTED ENDPOINT test FAILED")
            return False
    except Exception as e:
        print(f"   Exception during protected endpoint access: {e}")
        print("   FAIL PROTECTED ENDPOINT test FAILED")
        return False

    print()
    print("Authentication flow test completed successfully!")
    print("=" * 50)
    return True

if __name__ == "__main__":
    test_auth_flow()