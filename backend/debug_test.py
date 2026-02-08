"""
Debug script to test the user ID matching issue
"""
import uuid
from src.core.security import create_access_token, verify_token
from src.api.deps import verify_user_id_match
from fastapi import Request


def test_user_id_matching():
    # Create a mock user ID
    user_id = str(uuid.uuid4())
    print(f"Original user ID: {user_id}")
    
    # Create a token with this user ID
    token = create_access_token({"sub": user_id})
    print(f"Token created: {token[:50]}...")
    
    # Verify the token and extract user ID
    payload = verify_token(token)
    if payload:
        extracted_user_id = payload.get("sub")
        print(f"Extracted user ID from token: {extracted_user_id}")
        print(f"Types - Original: {type(user_id)}, Extracted: {type(extracted_user_id)}")
        print(f"Match: {user_id == extracted_user_id}")
    else:
        print("Failed to verify token")


if __name__ == "__main__":
    test_user_id_matching()