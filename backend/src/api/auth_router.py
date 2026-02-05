from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import Dict
from ..models.user import UserCreate, UserRead
from ..services.auth import authenticate_user, create_access_token, register_user
from ..database import get_session
from ..core.security import oauth2_scheme, get_current_user_from_token


router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/signup", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def signup(user_create: UserCreate, session: Session = Depends(get_session)):
    """
    Register a new user with email and password.

    Args:
        user_create: User registration data containing email and password
        session: Database session dependency

    Returns:
        UserRead: Created user data without password

    Raises:
        HTTPException: If email is already registered
    """
    try:
        db_user = register_user(session, user_create)
        return db_user
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Registration failed: {str(e)}"
        )


@router.post("/signin")
def signin(
    user_credentials: Dict[str, str],
    session: Session = Depends(get_session)
) -> Dict[str, str]:
    """
    Authenticate user with email and password, returning JWT token.

    Args:
        user_credentials: Dictionary containing email and password
        session: Database session dependency

    Returns:
        Dict: JWT access token and token type

    Raises:
        HTTPException: If credentials are invalid
    """
    email = user_credentials.get("email")
    password = user_credentials.get("password")

    if not email or not password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email and password are required"
        )

    user = authenticate_user(session, email, password)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create access token
    access_token = create_access_token(data={"sub": str(user.id)})

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.post("/signout")
def signout(token: str = Depends(oauth2_scheme)):
    """
    Logout the current user.

    Args:
        token: JWT token from authorization header (used for validation)

    Returns:
        Dict: Success message
    """
    # In a real application, you might want to add the token to a blacklist
    # for the remainder of its validity period
    return {"detail": "Successfully logged out"}