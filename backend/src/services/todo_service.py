from typing import List, Optional
from sqlmodel import Session, select
from fastapi import HTTPException, status
from uuid import UUID
from ..models.todo import Todo, TodoCreate, TodoUpdate
from ..models.user import User


def create_todo(session: Session, todo: TodoCreate, user_id: str) -> Todo:
    """
    Create a new todo for a specific user.

    Args:
        session: Database session
        todo: Todo creation data
        user_id: ID of the user creating the todo

    Returns:
        Created Todo object
    """
    db_todo = Todo(
        title=todo.title,
        description=todo.description,
        completed=todo.completed,
        user_id=UUID(user_id)  # Convert string to UUID object
    )

    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)

    return db_todo


def get_todos_by_user_id(session: Session, user_id: str, offset: int = 0, limit: int = 100) -> List[Todo]:
    """
    Get all tasks for a specific user.

    Args:
        session: Database session
        user_id: ID of the user whose tasks to retrieve
        offset: Offset for pagination
        limit: Limit for pagination

    Returns:
        List of Todo objects belonging to the user
    """
    statement = select(Todo).where(Todo.user_id == UUID(user_id)).offset(offset).limit(limit)
    todos = session.exec(statement).all()

    return todos


def get_todo_by_id_and_user_id(session: Session, todo_id: str, user_id: str) -> Optional[Todo]:
    """
    Get a specific todo by its ID and user ID.

    Args:
        session: Database session
        todo_id: ID of the todo to retrieve
        user_id: ID of the user who owns the todo

    Returns:
        Todo object if found and belongs to user, None otherwise
    """
    statement = select(Todo).where(Todo.id == UUID(todo_id), Todo.user_id == UUID(user_id))
    todo = session.exec(statement).first()

    return todo


def update_todo(session: Session, todo_id: str, todo_update: TodoUpdate, user_id: str) -> Optional[Todo]:
    """
    Update a specific todo by its ID if it belongs to the user.

    Args:
        session: Database session
        todo_id: ID of the todo to update
        todo_update: Todo update data
        user_id: ID of the user who owns the todo

    Returns:
        Updated Todo object if found and belongs to user, None otherwise

    Raises:
        HTTPException: If todo not found or doesn't belong to user
    """
    db_todo = get_todo_by_id_and_user_id(session, todo_id, user_id)

    if not db_todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found or does not belong to user"
        )

    # Update the todo with provided values
    todo_data = todo_update.dict(exclude_unset=True)
    for field, value in todo_data.items():
        setattr(db_todo, field, value)

    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)

    return db_todo


def delete_todo(session: Session, todo_id: str, user_id: str) -> bool:
    """
    Delete a specific todo by its ID if it belongs to the user.

    Args:
        session: Database session
        todo_id: ID of the todo to delete
        user_id: ID of the user who owns the todo

    Returns:
        True if todo was deleted, False if not found or doesn't belong to user
    """
    db_todo = get_todo_by_id_and_user_id(session, todo_id, user_id)

    if not db_todo:
        return False

    session.delete(db_todo)
    session.commit()

    return True