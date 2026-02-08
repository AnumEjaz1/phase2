from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import Dict
from ..models.user import UserRead
from ..database import get_session
from ..core.security import get_current_user_from_token

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me", response_model=UserRead)
def get_current_user(
    current_user_payload: Dict = Depends(get_current_user_from_token),
    session: Session = Depends(get_session)
) -> UserRead:
    """
    Get the current authenticated user's profile information.

    Args:
        current_user_payload: Current user's information from JWT token
        session: Database session dependency

    Returns:
        UserRead: Current user's profile data
    """
    user_id = current_user_payload.get("sub")

    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials"
        )

    # Query the database for the user
    from ..models.user import User
    # Convert user_id to string for comparison with CHAR(32) format in DB
    statement = select(User).where(User.id == user_id)
    user = session.exec(statement).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    # Return user data without sensitive information like password_hash
    return UserRead(
        id=user.id,
        email=user.email,
        created_at=user.created_at
    )