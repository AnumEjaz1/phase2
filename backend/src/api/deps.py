from fastapi import HTTPException, status, Depends, Request
from typing import Dict
from ..core.security import get_current_user_from_token


def verify_user_id_match(request: Request, current_user: Dict = Depends(get_current_user_from_token)) -> bool:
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
    # Extract the user_id from the path parameters
    path_params = request.path_params
    requested_user_id = path_params.get('user_id')

    # For routes like /api/users/{user_id}/todos/{id}, we need to make sure we get the user_id
    # The route pattern is /api/users/{user_id}/todos or /api/users/{user_id}/todos/{id}
    if not requested_user_id:
        # Extract from URL path if not in path_params
        import re
        match = re.search(r'/users/([^/]+)', str(request.url))
        if match:
            requested_user_id = match.group(1)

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