"""
Simple Test for Todo CRUD Operations
"""
import uuid
import requests

def test_simple_todo():
    """Simple test for todo operations."""

    print("Testing Simple Todo Operations...")
    print("=" * 40)

    # Base URL for the API
    BASE_URL = "http://localhost:8000/api"

    # Create a user
    user_email = f"testuser_{uuid.uuid4()}@example.com"
    user_password = "short123"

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
            return False
    except Exception as e:
        print(f"   Exception during user creation: {e}")
        return False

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
                return False
        else:
            print(f"   Error: {signin_response.json()}")
            return False
    except Exception as e:
        print(f"   Exception during login: {e}")
        return False

    # Prepare headers
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    # Step 3: Create a todo
    print("\n3. Creating a todo...")
    todo_data = {
        "title": "Test Todo",
        "description": "This is a test todo",
        "completed": False
    }

    try:
        create_todo_response = requests.post(f"{BASE_URL}/users/{user_id}/todos", json=todo_data, headers=headers)
        print(f"   Status Code: {create_todo_response.status_code}")

        if create_todo_response.status_code == 201:
            todo = create_todo_response.json()
            todo_id = todo['id']
            print(f"   Todo created: {todo['title']}")
            print(f"   Todo ID: {todo_id}")
        else:
            print(f"   Error: {create_todo_response.json()}")
            return False
    except Exception as e:
        print(f"   Exception during todo creation: {e}")
        return False

    # Step 4: Get user's todos
    print("\n4. Getting user's todos...")
    try:
        get_todos_response = requests.get(f"{BASE_URL}/users/{user_id}/todos", headers=headers)
        print(f"   Status Code: {get_todos_response.status_code}")

        if get_todos_response.status_code == 200:
            todos = get_todos_response.json()
            print(f"   Retrieved {len(todos)} todos")
            if len(todos) > 0:
                print("   PASS: User can access own todos")
            else:
                print("   FAIL: User should have at least one todo")
                return False
        else:
            print(f"   Error: {get_todos_response.json()}")
            return False
    except Exception as e:
        print(f"   Exception during getting todos: {e}")
        return False

    # Step 5: Update the todo
    print("\n5. Updating the todo...")
    update_data = {
        "title": "Updated Test Todo",
        "description": "This is an updated test todo",
        "completed": True
    }

    try:
        update_todo_response = requests.put(f"{BASE_URL}/users/{user_id}/todos/{todo_id}",
                                          json=update_data, headers=headers)
        print(f"   Status Code: {update_todo_response.status_code}")

        if update_todo_response.status_code == 200:
            updated_todo = update_todo_response.json()
            print(f"   Todo updated: {updated_todo['title']}")
            print("   PASS: User can update own todo")
        else:
            print(f"   Error: {update_todo_response.json()}")
            return False
    except Exception as e:
        print(f"   Exception during todo update: {e}")
        return False

    # Step 6: Delete the todo
    print("\n6. Deleting the todo...")
    try:
        delete_todo_response = requests.delete(f"{BASE_URL}/users/{user_id}/todos/{todo_id}", headers=headers)
        print(f"   Status Code: {delete_todo_response.status_code}")

        if delete_todo_response.status_code == 204:
            print("   Todo deleted successfully")
            print("   PASS: User can delete own todo")
        else:
            print(f"   Error: {delete_todo_response.json()}")
            return False
    except Exception as e:
        print(f"   Exception during todo deletion: {e}")
        return False

    print("\nSimple todo test completed successfully!")
    print("=" * 40)
    return True

if __name__ == "__main__":
    test_simple_todo()