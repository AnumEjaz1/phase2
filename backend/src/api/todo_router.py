from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import List
from ..models.todo import Todo, TodoCreate, TodoRead, TodoUpdate
from ..services.todo_service import (
    create_todo,
    get_todos_by_user_id,
    get_todo_by_id_and_user_id,
    update_todo,
    delete_todo
)
from ..database import get_session
from ..core.security import get_current_user_from_token
from ..api.deps import verify_user_id_match


router = APIRouter(tags=["Todos"])


@router.get("/{user_id}/todos", response_model=List[TodoRead])
def get_user_todos(
    user_id: str,
    _: bool = Depends(verify_user_id_match),
    session: Session = Depends(get_session)
):
    """
    Get all todos for the specified user.

    Args:
        user_id: ID of the user whose todos to retrieve
        _: Dependency verification that user_id matches authenticated user
        session: Database session dependency

    Returns:
        List[TodoRead]: List of todos belonging to the user
    """
    todos = get_todos_by_user_id(session, user_id)
    return todos


@router.post("/{user_id}/todos", response_model=TodoRead, status_code=status.HTTP_201_CREATED)
def create_user_todo(
    user_id: str,
    todo_create: TodoCreate,
    _: bool = Depends(verify_user_id_match),
    session: Session = Depends(get_session)
):
    """
    Create a new todo for the specified user.

    Args:
        user_id: ID of the user for whom to create the todo
        todo_create: Todo creation data
        _: Dependency verification that user_id matches authenticated user
        session: Database session dependency

    Returns:
        TodoRead: Created todo data
    """
    todo = create_todo(session, todo_create, user_id)
    return todo


@router.get("/{user_id}/todos/{id}", response_model=TodoRead)
def get_user_todo(
    user_id: str,
    id: str,
    _: bool = Depends(verify_user_id_match),
    session: Session = Depends(get_session)
):
    """
    Get a specific todo by ID for the specified user.

    Args:
        user_id: ID of the user who owns the todo
        id: ID of the todo to retrieve
        _: Dependency verification that user_id matches authenticated user
        session: Database session dependency

    Returns:
        TodoRead: Retrieved todo data

    Raises:
        HTTPException: If todo not found
    """
    todo = get_todo_by_id_and_user_id(session, id, user_id)

    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found or does not belong to user"
        )

    return todo


@router.put("/{user_id}/todos/{id}", response_model=TodoRead)
def update_user_todo(
    user_id: str,
    id: str,
    todo_update: TodoUpdate,
    _: bool = Depends(verify_user_id_match),
    session: Session = Depends(get_session)
):
    """
    Update a specific todo by ID for the specified user.

    Args:
        user_id: ID of the user who owns the todo
        id: ID of the todo to update
        todo_update: Todo update data
        _: Dependency verification that user_id matches authenticated user
        session: Database session dependency

    Returns:
        TodoRead: Updated todo data

    Raises:
        HTTPException: If todo not found
    """
    updated_todo = update_todo(session, id, todo_update, user_id)

    if not updated_todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found or does not belong to user"
        )

    return updated_todo


@router.delete("/{user_id}/todos/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user_todo(
    user_id: str,
    id: str,
    _: bool = Depends(verify_user_id_match),
    session: Session = Depends(get_session)
):
    """
    Delete a specific todo by ID for the specified user.

    Args:
        user_id: ID of the user who owns the todo
        id: ID of the todo to delete
        _: Dependency verification that user_id matches authenticated user
        session: Database session dependency

    Raises:
        HTTPException: If todo not found
    """
    success = delete_todo(session, id, user_id)

    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found or does not belong to user"
        )

    # Return 204 No Content on successful deletion
    return