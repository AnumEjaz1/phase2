from typing import Dict, Any, List
from datetime import datetime
import json
from .database import get_db_session
from ..models.task import Task

async def handle_add_task(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    Handle the add_task tool call
    Expected params: {"title": string, "description": string, "user_id": string}
    """
    title = params.get("title")
    description = params.get("description", "")
    user_id = params.get("user_id")
    
    # Validate required parameters
    if not title or not user_id:
        return {
            "task_id": None, 
            "status": "error", 
            "title": "", 
            "message": "Missing required parameters: title and user_id are required"
        }
    
    try:
        # Create task in database
        db = get_db_session()
        
        # Create new task
        new_task = Task(
            user_id=user_id,
            title=title,
            description=description,
            status="pending"
        )
        
        db.add(new_task)
        db.commit()
        db.refresh(new_task)
        
        db.close()
        
        return {
            "task_id": new_task.id,
            "status": "success",
            "title": new_task.title,
            "message": "Task added successfully"
        }
    except Exception as e:
        return {
            "task_id": None,
            "status": "error",
            "title": "",
            "message": f"Failed to add task: {str(e)}"
        }

async def handle_list_tasks(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    Handle the list_tasks tool call
    Expected params: {"user_id": string, "status": string (optional)}
    """
    user_id = params.get("user_id")
    status = params.get("status", "all")  # "all", "pending", "completed", "deleted"
    
    # Validate user_id
    if not user_id:
        return {
            "tasks": [],
            "count": 0,
            "message": "Missing user_id parameter"
        }
    
    try:
        # Query tasks from database based on user_id and status
        db = get_db_session()
        
        query = db.query(Task).filter(Task.user_id == user_id)
        
        if status != "all":
            query = query.filter(Task.status == status)
        
        tasks = query.all()
        
        # Format tasks for response
        tasks_list = []
        for task in tasks:
            tasks_list.append({
                "task_id": task.id,
                "title": task.title,
                "status": task.status,
                "description": task.description or ""
            })
        
        db.close()
        
        return {
            "tasks": tasks_list,
            "count": len(tasks_list),
            "message": "Tasks retrieved successfully"
        }
    except Exception as e:
        return {
            "tasks": [],
            "count": 0,
            "message": f"Failed to retrieve tasks: {str(e)}"
        }

async def handle_complete_task(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    Handle the complete_task tool call
    Expected params: {"task_id": integer, "user_id": string}
    """
    task_id = params.get("task_id")
    user_id = params.get("user_id")
    
    # Validate parameters
    if not task_id or not user_id:
        return {
            "task_id": task_id,
            "status": "error",
            "title": "",
            "message": "Missing required parameters: task_id and user_id are required"
        }
    
    try:
        # Verify task exists and belongs to user
        db = get_db_session()
        
        task = db.query(Task).filter(Task.id == task_id, Task.user_id == user_id).first()
        
        if not task:
            db.close()
            return {
                "task_id": task_id,
                "status": "error",
                "title": "",
                "message": "Task not found or does not belong to user"
            }
        
        # Update task status to completed
        task.status = "completed"
        task.updated_at = datetime.utcnow()
        db.commit()
        
        db.close()
        
        return {
            "task_id": task.id,
            "status": "success",
            "title": task.title,
            "message": "Task completed successfully"
        }
    except Exception as e:
        return {
            "task_id": task_id,
            "status": "error",
            "title": "",
            "message": f"Failed to complete task: {str(e)}"
        }

async def handle_delete_task(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    Handle the delete_task tool call
    Expected params: {"task_id": integer, "user_id": string}
    """
    task_id = params.get("task_id")
    user_id = params.get("user_id")
    
    # Validate parameters
    if not task_id or not user_id:
        return {
            "task_id": task_id,
            "status": "error",
            "title": "",
            "message": "Missing required parameters: task_id and user_id are required"
        }
    
    try:
        # Verify task exists and belongs to user
        db = get_db_session()
        
        task = db.query(Task).filter(Task.id == task_id, Task.user_id == user_id).first()
        
        if not task:
            db.close()
            return {
                "task_id": task_id,
                "status": "error",
                "title": "",
                "message": "Task not found or does not belong to user"
            }
        
        # Update task status to deleted (soft delete)
        task.status = "deleted"
        task.updated_at = datetime.utcnow()
        db.commit()
        
        db.close()
        
        return {
            "task_id": task.id,
            "status": "success",
            "title": task.title,
            "message": "Task deleted successfully"
        }
    except Exception as e:
        return {
            "task_id": task_id,
            "status": "error",
            "title": "",
            "message": f"Failed to delete task: {str(e)}"
        }

async def handle_update_task(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    Handle the update_task tool call
    Expected params: {"task_id": integer, "user_id": string, "title": string (optional), "description": string (optional)}
    """
    task_id = params.get("task_id")
    user_id = params.get("user_id")
    title = params.get("title")
    description = params.get("description")
    
    # Validate required parameters
    if not task_id or not user_id:
        return {
            "task_id": task_id,
            "status": "error",
            "title": "",
            "message": "Missing required parameters: task_id and user_id are required"
        }
    
    # At least one field to update must be provided
    if title is None and description is None:
        return {
            "task_id": task_id,
            "status": "error",
            "title": "",
            "message": "At least one field (title or description) must be provided for update"
        }
    
    try:
        # Verify task exists and belongs to user
        db = get_db_session()
        
        task = db.query(Task).filter(Task.id == task_id, Task.user_id == user_id).first()
        
        if not task:
            db.close()
            return {
                "task_id": task_id,
                "status": "error",
                "title": "",
                "message": "Task not found or does not belong to user"
            }
        
        # Update task fields if provided
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        
        task.updated_at = datetime.utcnow()
        db.commit()
        
        db.close()
        
        return {
            "task_id": task.id,
            "status": "success",
            "title": task.title,
            "message": "Task updated successfully"
        }
    except Exception as e:
        return {
            "task_id": task_id,
            "status": "error",
            "title": "",
            "message": f"Failed to update task: {str(e)}"
        }