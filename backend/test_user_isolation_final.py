"""
Final Test Script to Verify User Isolation and CRUD Operations
"""
import uuid
import requests

def test_user_isolation():
    """Test user isolation functionality."""

    print("Testing User Isolation and CRUD Operations...")
    print("=" * 60)

    # Base URL for the API
    BASE_URL = "http://localhost:8000/api"

    # Create two different users
    user1_email = f"user1_{uuid.uuid4()}@example.com"
    user1_password = "short123"
    user2_email = f"user2_{uuid.uuid4()}@example.com"
    user2_password = "short123"

    print(f"User 1 email: {user1_email}")
    print(f"User 2 email: {user2_email}")
    print()

    # Step 1: Create User 1
    print("1. Creating User 1...")
    user1_signup_data = {
        "email": user1_email,
        "password": user1_password
    }

    try:
        user1_signup_response = requests.post(f"{BASE_URL}/auth/signup", json=user1_signup_data)
        print(f"   Status Code: {user1_signup_response.status_code}")

        if user1_signup_response.status_code == 201:
            user1_data = user1_signup_response.json()
            user1_id = user1_data['id']
            print(f"   User 1 created successfully: {user1_data['email']}")
            print(f"   User 1 ID: {user1_id}")
            print("   PASS: User 1 creation")
        else:
            print(f"   Error: {user1_signup_response.json()}")
            print("   FAIL: User 1 creation")
            return False
    except Exception as e:
        print(f"   Exception during User 1 creation: {e}")
        print("   FAIL: User 1 creation")
        return False

    print()

    # Step 2: Create User 2
    print("2. Creating User 2...")
    user2_signup_data = {
        "email": user2_email,
        "password": user2_password
    }

    try:
        user2_signup_response = requests.post(f"{BASE_URL}/auth/signup", json=user2_signup_data)
        print(f"   Status Code: {user2_signup_response.status_code}")

        if user2_signup_response.status_code == 201:
            user2_data = user2_signup_response.json()
            user2_id = user2_data['id']
            print(f"   User 2 created successfully: {user2_data['email']}")
            print(f"   User 2 ID: {user2_id}")
            print("   PASS: User 2 creation")
        else:
            print(f"   Error: {user2_signup_response.json()}")
            print("   FAIL: User 2 creation")
            return False
    except Exception as e:
        print(f"   Exception during User 2 creation: {e}")
        print("   FAIL: User 2 creation")
        return False

    print()

    # Step 3: Login User 1 and get token
    print("3. Logging in User 1...")
    user1_signin_data = {
        "email": user1_email,
        "password": user1_password
    }

    try:
        user1_signin_response = requests.post(f"{BASE_URL}/auth/signin", json=user1_signin_data)
        print(f"   Status Code: {user1_signin_response.status_code}")

        if user1_signin_response.status_code == 200:
            user1_auth_data = user1_signin_response.json()
            user1_token = user1_auth_data.get('access_token')

            if user1_token:
                print(f"   User 1 token received: {user1_token[:30]}...")
                print("   PASS: User 1 login")
            else:
                print("   Error: No token received for User 1")
                print("   FAIL: User 1 login")
                return False
        else:
            print(f"   Error: {user1_signin_response.json()}")
            print("   FAIL: User 1 login")
            return False
    except Exception as e:
        print(f"   Exception during User 1 login: {e}")
        print("   FAIL: User 1 login")
        return False

    print()

    # Step 4: Login User 2 and get token
    print("4. Logging in User 2...")
    user2_signin_data = {
        "email": user2_email,
        "password": user2_password
    }

    try:
        user2_signin_response = requests.post(f"{BASE_URL}/auth/signin", json=user2_signin_data)
        print(f"   Status Code: {user2_signin_response.status_code}")

        if user2_signin_response.status_code == 200:
            user2_auth_data = user2_signin_response.json()
            user2_token = user2_auth_data.get('access_token')

            if user2_token:
                print(f"   User 2 token received: {user2_token[:30]}...")
                print("   PASS: User 2 login")
            else:
                print("   Error: No token received for User 2")
                print("   FAIL: User 2 login")
                return False
        else:
            print(f"   Error: {user2_signin_response.json()}")
            print("   FAIL: User 2 login")
            return False
    except Exception as e:
        print(f"   Exception during User 2 login: {e}")
        print("   FAIL: User 2 login")
        return False

    print()

    # Step 5: User 1 creates a todo
    print("5. User 1 creating a todo...")
    user1_headers = {
        "Authorization": f"Bearer {user1_token}",
        "Content-Type": "application/json"
    }

    todo1_data = {
        "title": "User 1's Todo",
        "description": "This is a todo created by User 1",
        "completed": False
    }

    try:
        user1_create_todo_response = requests.post(f"{BASE_URL}/users/{user1_id}/todos", json=todo1_data, headers=user1_headers)
        print(f"   Status Code: {user1_create_todo_response.status_code}")

        if user1_create_todo_response.status_code == 201:
            user1_todo = user1_create_todo_response.json()
            user1_todo_id = user1_todo['id']
            print(f"   Todo created by User 1: {user1_todo['title']}")
            print(f"   Todo ID: {user1_todo_id}")
            print("   PASS: User 1 todo creation")
        else:
            print(f"   Error: {user1_create_todo_response.json()}")
            print("   FAIL: User 1 todo creation")
            return False
    except Exception as e:
        print(f"   Exception during User 1 todo creation: {e}")
        print("   FAIL: User 1 todo creation")
        return False

    print()

    # Step 6: User 2 creates a todo
    print("6. User 2 creating a todo...")
    user2_headers = {
        "Authorization": f"Bearer {user2_token}",
        "Content-Type": "application/json"
    }

    todo2_data = {
        "title": "User 2's Todo",
        "description": "This is a todo created by User 2",
        "completed": False
    }

    try:
        user2_create_todo_response = requests.post(f"{BASE_URL}/users/{user2_id}/todos", json=todo2_data, headers=user2_headers)
        print(f"   Status Code: {user2_create_todo_response.status_code}")

        if user2_create_todo_response.status_code == 201:
            user2_todo = user2_create_todo_response.json()
            user2_todo_id = user2_todo['id']
            print(f"   Todo created by User 2: {user2_todo['title']}")
            print(f"   Todo ID: {user2_todo_id}")
            print("   PASS: User 2 todo creation")
        else:
            print(f"   Error: {user2_create_todo_response.json()}")
            print("   FAIL: User 2 todo creation")
            return False
    except Exception as e:
        print(f"   Exception during User 2 todo creation: {e}")
        print("   FAIL: User 2 todo creation")
        return False

    print()

    # Step 7: Test user isolation - User 1 tries to access User 2's todos
    print("7. Testing user isolation - User 1 trying to access User 2's todos...")
    try:
        user1_access_user2_todos_response = requests.get(f"{BASE_URL}/users/{user2_id}/todos", headers=user1_headers)
        print(f"   Status Code: {user1_access_user2_todos_response.status_code}")

        if user1_access_user2_todos_response.status_code == 403:
            print("   PASS: User isolation working - User 1 cannot access User 2's todos")
        elif user1_access_user2_todos_response.status_code == 404:
            print("   PASS: User isolation working - User 1 cannot access User 2's todos (not found)")
        else:
            print(f"   FAIL: User 1 was able to access User 2's todos (unexpected status: {user1_access_user2_todos_response.status_code})")
            return False
    except Exception as e:
        print(f"   Exception during user isolation test: {e}")
        print("   FAIL: User isolation test")
        return False

    print()

    # Step 8: Test user isolation - User 2 tries to access User 1's todos
    print("8. Testing user isolation - User 2 trying to access User 1's todos...")
    try:
        user2_access_user1_todos_response = requests.get(f"{BASE_URL}/users/{user1_id}/todos", headers=user2_headers)
        print(f"   Status Code: {user2_access_user1_todos_response.status_code}")

        if user2_access_user1_todos_response.status_code == 403:
            print("   PASS: User isolation working - User 2 cannot access User 1's todos")
        elif user2_access_user1_todos_response.status_code == 404:
            print("   PASS: User isolation working - User 2 cannot access User 1's todos (not found)")
        else:
            print(f"   FAIL: User 2 was able to access User 1's todos (unexpected status: {user2_access_user1_todos_response.status_code})")
            return False
    except Exception as e:
        print(f"   Exception during user isolation test: {e}")
        print("   FAIL: User isolation test")
        return False

    print()

    # Step 9: Verify that users can access their own todos
    print("9. Verifying users can access their own todos...")

    # User 1 gets own todos
    try:
        user1_get_own_todos_response = requests.get(f"{BASE_URL}/users/{user1_id}/todos", headers=user1_headers)
        print(f"   User 1 getting own todos status: {user1_get_own_todos_response.status_code}")

        if user1_get_own_todos_response.status_code == 200:
            user1_todos = user1_get_own_todos_response.json()
            print(f"   User 1 retrieved {len(user1_todos)} todos")
            if len(user1_todos) > 0:
                print("   PASS: User 1 can access own todos")
            else:
                print("   FAIL: User 1 should have at least one todo")
                return False
        else:
            print(f"   Error getting User 1's todos: {user1_get_own_todos_response.json()}")
            print("   FAIL: User 1 getting own todos")
            return False
    except Exception as e:
        print(f"   Exception getting User 1's todos: {e}")
        print("   FAIL: User 1 getting own todos")
        return False

    # User 2 gets own todos
    try:
        user2_get_own_todos_response = requests.get(f"{BASE_URL}/users/{user2_id}/todos", headers=user2_headers)
        print(f"   User 2 getting own todos status: {user2_get_own_todos_response.status_code}")

        if user2_get_own_todos_response.status_code == 200:
            user2_todos = user2_get_own_todos_response.json()
            print(f"   User 2 retrieved {len(user2_todos)} todos")
            if len(user2_todos) > 0:
                print("   PASS: User 2 can access own todos")
            else:
                print("   FAIL: User 2 should have at least one todo")
                return False
        else:
            print(f"   Error getting User 2's todos: {user2_get_own_todos_response.json()}")
            print("   FAIL: User 2 getting own todos")
            return False
    except Exception as e:
        print(f"   Exception getting User 2's todos: {e}")
        print("   FAIL: User 2 getting own todos")
        return False

    print()
    print("User isolation tests completed successfully!")
    print("=" * 60)
    return True

if __name__ == "__main__":
    test_user_isolation()