from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session
from openai import OpenAI
import json
import asyncio
import jwt
from datetime import datetime, timedelta

from ..config import OPENAI_API_KEY
from ..mcp_server.database import get_db_session
from ..services.conversation_service import get_conversation_history, build_agent_context, create_new_conversation
from ..services.message_service import store_user_message, store_assistant_message

router = APIRouter()
security = HTTPBearer()

# Secret key for JWT (in production, use a strong secret from environment)
JWT_SECRET = "chat_assistant_secret_key_change_in_production"

def create_access_token(data: dict):
    """Create a JWT token"""
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=30)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, JWT_SECRET, algorithm="HS256")
    return encoded_jwt

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """Verify the JWT token"""
    try:
        payload = jwt.decode(credentials.credentials, JWT_SECRET, algorithms=["HS256"])
        user_id = payload.get("user_id")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid authentication")
        return user_id
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid authentication")

# Request/Response models
class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[int] = None

class ToolCall(BaseModel):
    id: str
    function: Dict[str, Any]
    type: str = "function"

class MessageResponse(BaseModel):
    role: str
    content: str
    tool_calls: Optional[List[ToolCall]] = None

class ChatResponse(BaseModel):
    conversation_id: int
    response: str
    tool_calls: Optional[List[ToolCall]] = None
    messages: List[MessageResponse]

# Models for the todos API
class TodoItem(BaseModel):
    id: Optional[int] = None
    title: str
    description: Optional[str] = None
    completed: bool = False

class TodoRequest(BaseModel):
    title: str
    description: Optional[str] = None

class SigninRequest(BaseModel):
    email: str
    password: str

class SigninResponse(BaseModel):
    access_token: str
    token_type: str

# Initialize OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

# Define the tools that the assistant can use (these correspond to our MCP tools)
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "add_task",
            "description": "Add a new task to the user's task list",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Title of the task"},
                    "description": {"type": "string", "description": "Description of the task"},
                    "user_id": {"type": "string", "description": "ID of the user"}
                },
                "required": ["title", "user_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "list_tasks",
            "description": "List tasks for the user",
            "parameters": {
                "type": "object",
                "properties": {
                    "user_id": {"type": "string", "description": "ID of the user"},
                    "status": {"type": "string", "description": "Filter by status: all, pending, completed, deleted", "enum": ["all", "pending", "completed", "deleted"]}
                },
                "required": ["user_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "complete_task",
            "description": "Mark a task as completed",
            "parameters": {
                "type": "object",
                "properties": {
                    "task_id": {"type": "integer", "description": "ID of the task to complete"},
                    "user_id": {"type": "string", "description": "ID of the user"}
                },
                "required": ["task_id", "user_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "delete_task",
            "description": "Mark a task as deleted",
            "parameters": {
                "type": "object",
                "properties": {
                    "task_id": {"type": "integer", "description": "ID of the task to delete"},
                    "user_id": {"type": "string", "description": "ID of the user"}
                },
                "required": ["task_id", "user_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "update_task",
            "description": "Update an existing task",
            "parameters": {
                "type": "object",
                "properties": {
                    "task_id": {"type": "integer", "description": "ID of the task to update"},
                    "user_id": {"type": "string", "description": "ID of the user"},
                    "title": {"type": "string", "description": "New title for the task (optional)"},
                    "description": {"type": "string", "description": "New description for the task (optional)"}
                },
                "required": ["task_id", "user_id"]
            }
        }
    }
]

@router.post("/api/auth/signin", response_model=SigninResponse)
async def signin(signin_request: SigninRequest):
    """
    Basic signin endpoint that creates a JWT token
    In a real implementation, this would verify credentials against a user database
    """
    # For this demo, we'll just create a token based on the email
    # In a real implementation, you would verify the password against a stored hash
    user_id = signin_request.email  # In a real app, this would be the user's ID from the database
    
    # Create access token
    access_token = create_access_token(data={"user_id": user_id})
    
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

@router.post("/api/{user_id}/chat", response_model=ChatResponse)
async def chat_endpoint(user_id: str, request: ChatRequest, current_user_id: str = Depends(verify_token)):
    """
    Main chat endpoint that follows the flow:
    1. Fetch conversation history from DB if conversation_id provided
    2. Build agent context with history
    3. Store user message in DB
    4. Run agent with context
    5. Execute MCP tool calls returned by agent
    6. Store assistant message in DB
    7. Return response with tool_calls array
    """
    # Verify that the authenticated user matches the requested user_id
    if current_user_id != user_id:
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Get database session
    db = get_db_session()
    
    try:
        # 1. Handle conversation creation/retrieval
        conversation_id = request.conversation_id
        if not conversation_id:
            # Create new conversation
            conversation = create_new_conversation(db, user_id)
            conversation_id = conversation.id
        else:
            # Verify conversation belongs to user
            from ..models.conversation import Conversation
            conversation = db.query(Conversation).filter(
                Conversation.id == conversation_id,
                Conversation.user_id == user_id
            ).first()
            
            if not conversation:
                raise HTTPException(status_code=404, detail="Conversation not found or does not belong to user")
        
        # 2. Fetch conversation history from DB
        messages = get_conversation_history(db, conversation_id, user_id)
        
        # 3. Build agent context with history
        context = build_agent_context(messages)
        
        # 4. Store user message in DB
        user_msg = store_user_message(db, conversation_id, user_id, request.message)
        
        # Add the new user message to context
        context.append({"role": "user", "content": request.message})
        
        # 5. Run agent with context and tools
        try:
            # First, get the initial response from the assistant
            response = client.chat.completions.create(
                model="gpt-4-turbo",  # or another appropriate model
                messages=context,
                tools=TOOLS,
                tool_choice="auto"
            )
            
            # Process the response
            assistant_message = response.choices[0].message
            
            # If the assistant wants to call tools, execute them
            if assistant_message.tool_calls:
                # Add the assistant's message with tool calls to the context
                context.append({
                    "role": "assistant",
                    "content": assistant_message.content or "",
                    "tool_calls": [
                        {
                            "id": tool_call.id,
                            "function": {
                                "name": tool_call.function.name,
                                "arguments": tool_call.function.arguments
                            },
                            "type": "function"
                        } for tool_call in assistant_message.tool_calls
                    ]
                })
                
                # Execute each tool call
                for tool_call in assistant_message.tool_calls:
                    function_name = tool_call.function.name
                    function_args = json.loads(tool_call.function.arguments)
                    
                    # Ensure user_id is included in the function args
                    function_args["user_id"] = user_id
                    
                    # Import the appropriate tool handler
                    from ..mcp_server.tools import (
                        handle_add_task,
                        handle_list_tasks,
                        handle_complete_task,
                        handle_delete_task,
                        handle_update_task
                    )
                    
                    # Execute the appropriate function based on the tool name
                    if function_name == "add_task":
                        tool_response = await handle_add_task(function_args)
                    elif function_name == "list_tasks":
                        tool_response = await handle_list_tasks(function_args)
                    elif function_name == "complete_task":
                        tool_response = await handle_complete_task(function_args)
                    elif function_name == "delete_task":
                        tool_response = await handle_delete_task(function_args)
                    elif function_name == "update_task":
                        tool_response = await handle_update_task(function_args)
                    else:
                        tool_response = {"error": f"Unknown tool: {function_name}"}
                    
                    # Add the tool response to the context
                    context.append({
                        "role": "tool",
                        "content": json.dumps(tool_response),
                        "tool_call_id": tool_call.id
                    })
                
                # Get the final response after tool execution
                final_response = client.chat.completions.create(
                    model="gpt-4-turbo",
                    messages=context,
                    tools=TOOLS  # Still provide tools in case more are needed
                )
                
                final_assistant_message = final_response.choices[0].message
            else:
                # If no tool calls were made, use the initial response
                final_assistant_message = assistant_message
            
            # 6. Store assistant message in DB
            assistant_msg = store_assistant_message(
                db, 
                conversation_id, 
                user_id, 
                final_assistant_message.content or "",
                tool_calls=getattr(final_assistant_message, 'tool_calls', None)
            )
            
            # Prepare response
            tool_calls = []
            if final_assistant_message.tool_calls:
                for tool_call in final_assistant_message.tool_calls:
                    tool_calls.append({
                        "id": tool_call.id,
                        "function": {
                            "name": tool_call.function.name,
                            "arguments": tool_call.function.arguments
                        },
                        "type": "function"
                    })
            
            response_messages = [
                MessageResponse(
                    role="assistant",
                    content=final_assistant_message.content or "",
                    tool_calls=[ToolCall(**tc) for tc in tool_calls] if tool_calls else None
                )
            ]
            
            return ChatResponse(
                conversation_id=conversation_id,
                response=final_assistant_message.content or "",
                tool_calls=[ToolCall(**tc) for tc in tool_calls] if tool_calls else None,
                messages=response_messages
            )
            
        except Exception as e:
            # If there's an error with the AI service, return a generic response
            error_msg = f"Sorry, I encountered an error processing your request: {str(e)}"
            
            # Store error message in DB
            assistant_msg = store_assistant_message(
                db, 
                conversation_id, 
                user_id, 
                error_msg
            )
            
            return ChatResponse(
                conversation_id=conversation_id,
                response=error_msg,
                tool_calls=None,
                messages=[MessageResponse(role="assistant", content=error_msg)]
            )
    
    finally:
        db.close()

# New endpoints to handle the expected todos API
@router.post("/api/users/{user_id}/todos", response_model=TodoItem)
async def create_todo(user_id: str, todo: TodoRequest, current_user_id: str = Depends(verify_token)):
    """
    Create a new todo item for the user
    This endpoint matches the expected API structure from the logs
    """
    # Verify that the authenticated user matches the requested user_id
    if current_user_id != user_id:
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Get database session
    db = get_db_session()
    
    try:
        # Import Task model
        from ..models.task import Task
        
        # Create new task (todo) in the database
        new_task = Task(
            user_id=user_id,
            title=todo.title,
            description=todo.description,
            status="pending"
        )
        
        db.add(new_task)
        db.commit()
        db.refresh(new_task)
        
        # Return the created todo item
        return TodoItem(
            id=new_task.id,
            title=new_task.title,
            description=new_task.description,
            completed=(new_task.status == "completed")
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating todo: {str(e)}")
    finally:
        db.close()

@router.get("/api/users/{user_id}/todos", response_model=List[TodoItem])
async def get_todos(user_id: str, current_user_id: str = Depends(verify_token)):
    """
    Get all todo items for the user
    This endpoint matches the expected API structure from the logs
    """
    # Verify that the authenticated user matches the requested user_id
    if current_user_id != user_id:
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Get database session
    db = get_db_session()
    
    try:
        # Import Task model
        from ..models.task import Task
        
        # Query tasks for the user
        tasks = db.query(Task).filter(Task.user_id == user_id).all()
        
        # Convert to TodoItem format
        todos = []
        for task in tasks:
            todos.append(TodoItem(
                id=task.id,
                title=task.title,
                description=task.description,
                completed=(task.status == "completed")
            ))
        
        return todos
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting todos: {str(e)}")
    finally:
        db.close()

@router.put("/api/users/{user_id}/todos/{todo_id}", response_model=TodoItem)
async def update_todo(user_id: str, todo_id: int, todo: TodoRequest, current_user_id: str = Depends(verify_token)):
    """
    Update a specific todo item for the user
    This endpoint matches the expected API structure from the logs
    """
    # Verify that the authenticated user matches the requested user_id
    if current_user_id != user_id:
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Get database session
    db = get_db_session()
    
    try:
        # Import Task model
        from ..models.task import Task
        
        # Find the task
        task = db.query(Task).filter(
            Task.id == todo_id,
            Task.user_id == user_id
        ).first()
        
        if not task:
            raise HTTPException(status_code=404, detail="Todo not found")
        
        # Update the task
        task.title = todo.title
        task.description = todo.description
        # Note: In a real implementation, we might want to preserve the status
        
        db.commit()
        db.refresh(task)
        
        # Return the updated todo item
        return TodoItem(
            id=task.id,
            title=task.title,
            description=task.description,
            completed=(task.status == "completed")
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error updating todo: {str(e)}")
    finally:
        db.close()

@router.delete("/api/users/{user_id}/todos/{todo_id}")
async def delete_todo(user_id: str, todo_id: int, current_user_id: str = Depends(verify_token)):
    """
    Delete a specific todo item for the user
    This endpoint matches the expected API structure from the logs
    """
    # Verify that the authenticated user matches the requested user_id
    if current_user_id != user_id:
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Get database session
    db = get_db_session()
    
    try:
        # Import Task model
        from ..models.task import Task
        
        # Find the task
        task = db.query(Task).filter(
            Task.id == todo_id,
            Task.user_id == user_id
        ).first()
        
        if not task:
            raise HTTPException(status_code=404, detail="Todo not found")
        
        # Mark as deleted (or actually delete depending on requirements)
        # Using soft delete by changing status to 'deleted'
        task.status = "deleted"
        db.commit()
        
        return {"message": "Todo deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting todo: {str(e)}")
    finally:
        db.close()

@router.patch("/api/users/{user_id}/todos/{todo_id}/toggle", response_model=TodoItem)
async def toggle_todo_status(user_id: str, todo_id: int, current_user_id: str = Depends(verify_token)):
    """
    Toggle the completion status of a specific todo item
    This endpoint matches the expected API structure from the logs
    """
    # Verify that the authenticated user matches the requested user_id
    if current_user_id != user_id:
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Get database session
    db = get_db_session()
    
    try:
        # Import Task model
        from ..models.task import Task
        
        # Find the task
        task = db.query(Task).filter(
            Task.id == todo_id,
            Task.user_id == user_id
        ).first()
        
        if not task:
            raise HTTPException(status_code=404, detail="Todo not found")
        
        # Toggle the status
        if task.status == "completed":
            task.status = "pending"
        else:
            task.status = "completed"
        
        db.commit()
        db.refresh(task)
        
        # Return the updated todo item
        return TodoItem(
            id=task.id,
            title=task.title,
            description=task.description,
            completed=(task.status == "completed")
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error toggling todo status: {str(e)}")
    finally:
        db.close()