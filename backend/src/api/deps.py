from fastapi import HTTPException, status, Depends, Request
from typing import Dict
from ..core.security import get_current_user_from_token


def verify_user_id_match(
    request: Request,
    current_user: Dict = Depends(get_current_user_from_token)
) -> bool:
    """
    Verify that the authenticated user's ID matches the requested user ID from the path.

    Args:
        request: The HTTP request object to extract path parameters
        current_user: Current authenticated user from JWT token (contains user info)

    Returns:
        bool: True if user IDs match, raises HTTPException otherwise

    Raises:
        HTTPException: If user IDs don't match (403 Forbidden)
    """

    # Extract user_id from path
    requested_user_id = request.path_params.get("user_id")

    if not requested_user_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User ID not found in request path"
        )

    authenticated_user_id = current_user.get("sub")

    if authenticated_user_id != requested_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: User ID mismatch. You can only access your own resources."
        )

    return True
