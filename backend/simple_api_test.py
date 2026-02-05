"""
Simple API Test Script
"""

import requests
import uuid

def simple_api_test():
    """Simple test to verify the API is working."""

    print("Simple API Test")
    print("=" * 30)

    BASE_URL = "http://localhost:8000/api"

    # Test health endpoint
    try:
        response = requests.get(f"{BASE_URL}/../health")
        print(f"Health check: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"Health check failed: {e}")

    # Test root endpoint
    try:
        response = requests.get(f"{BASE_URL}/..")
        print(f"Root endpoint: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"Root endpoint failed: {e}")

    # Try with an extremely short password
    test_email = f"test_{uuid.uuid4()}@example.com"
    test_password = "p"

    print(f"\nTrying signup with email: {test_email} and password: '{test_password}'")

    try:
        response = requests.post(f"{BASE_URL}/auth/signup", json={
            "email": test_email,
            "password": test_password
        })
        print(f"Signup response: {response.status_code}")
        if response.status_code != 201:
            print(f"Error: {response.json()}")
    except Exception as e:
        print(f"Signup request failed: {e}")

if __name__ == "__main__":
    simple_api_test()