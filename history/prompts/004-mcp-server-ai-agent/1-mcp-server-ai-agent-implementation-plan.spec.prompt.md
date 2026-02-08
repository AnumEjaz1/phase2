# 004-MCP Server & AI Agent - Implementation Plan

## Overview
Detailed implementation plan for MCP server with 5 tools, OpenAI Agents SDK integration, and stateless chat endpoint with database-persisted conversations.

## Implementation Approach
Follow iterative development approach, implementing and testing each component before moving to the next phase.

## Phase 1: Database Setup Implementation
### 1.1 Create Conversation Model
```python
# File: models/conversation.py
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class Conversation(SQLModel, table=True):
    id: int = Field(primary_key=True)
    user_id: str
    title: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"onupdate": datetime.utcnow})
```

### 1.2 Create Message Model
```python
# File: models/message.py
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class Message(SQLModel, table=True):
    id: int = Field(primary_key=True)
    conversation_id: int = Field(foreign_key="conversation.id")
    user_id: str
    role: str  # "user", "assistant", "tool"
    content: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    tool_calls: Optional[dict] = None  # JSON for tool calls
    tool_responses: Optional[dict] = None  # JSON for tool responses
```

### 1.3 Database Migration Implementation
- Create Alembic migration script
- Test migration on development database
- Verify foreign key constraints work properly

## Phase 2: MCP Server Implementation
### 2.1 Initialize MCP Server
```python
# File: mcp_server/server.py
from mcp.server import Server

server = Server("todo-mcp-server")
```

### 2.2 Implement add_task Tool
```python
# File: mcp_server/tools.py
@server.call_tool.on("add_task")
async def handle_add_task(params: dict):
    # Extract parameters
    title = params.get("title")
    description = params.get("description", "")
    user_id = params.get("user_id")
    
    # Validate required parameters
    if not title or not user_id:
        return {"task_id": None, "status": "error", "title": "", "message": "Missing required parameters"}
    
    # Create task in database
    # Return success response
    return {"task_id": new_task_id, "status": "success", "title": title, "message": "Task added successfully"}
```

### 2.3 Implement list_tasks Tool
```python
# File: mcp_server/tools.py
@server.call_tool.on("list_tasks")
async def handle_list_tasks(params: dict):
    user_id = params.get("user_id")
    status = params.get("status", "all")  # "all", "pending", "completed", "deleted"
    
    # Validate user_id
    if not user_id:
        return {"tasks": [], "count": 0, "message": "Missing user_id"}
    
    # Query tasks from database based on user_id and status
    # Return tasks list
    return {"tasks": tasks_list, "count": len(tasks_list)}
```

### 2.4 Implement complete_task Tool
```python
# File: mcp_server/tools.py
@server.call_tool.on("complete_task")
async def handle_complete_task(params: dict):
    task_id = params.get("task_id")
    user_id = params.get("user_id")
    
    # Validate parameters
    if not task_id or not user_id:
        return {"task_id": task_id, "status": "error", "title": "", "message": "Missing required parameters"}
    
    # Verify task exists and belongs to user
    # Update task status to completed
    # Return response
    return {"task_id": task_id, "status": "success", "title": task_title, "message": "Task completed"}
```

### 2.5 Implement delete_task Tool
```python
# File: mcp_server/tools.py
@server.call_tool.on("delete_task")
async def handle_delete_task(params: dict):
    task_id = params.get("task_id")
    user_id = params.get("user_id")
    
    # Validate parameters
    if not task_id or not user_id:
        return {"task_id": task_id, "status": "error", "title": "", "message": "Missing required parameters"}
    
    # Verify task exists and belongs to user
    # Update task status to deleted
    # Return response
    return {"task_id": task_id, "status": "success", "title": task_title, "message": "Task deleted"}
```

### 2.6 Implement update_task Tool
```python
# File: mcp_server/tools.py
@server.call_tool.on("update_task")
async def handle_update_task(params: dict):
    task_id = params.get("task_id")
    user_id = params.get("user_id")
    title = params.get("title")
    description = params.get("description")
    
    # Validate parameters
    if not task_id or not user_id:
        return {"task_id": task_id, "status": "error", "title": "", "message": "Missing required parameters"}
    
    # Verify task exists and belongs to user
    # Update task fields
    # Return response
    return {"task_id": task_id, "status": "success", "title": updated_title, "message": "Task updated"}
```

## Phase 3: OpenAI Agent Configuration
### 3.1 Set Up OpenAI Assistant
```python
# File: ai_agent/assistant.py
import openai
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Create assistant with tools
assistant = client.beta.assistants.create(
    name="Todo Assistant",
    instructions="You are a helpful assistant for managing tasks. Use the provided tools to add, list, complete, delete, and update tasks.",
    model="gpt-4-turbo",
    tools=[
        # Define tools that map to MCP functions
    ]
)
```

### 3.2 Natural Language Understanding Configuration
- Configure assistant to recognize commands like "Add buy milk", "Show pending tasks", etc.
- Map natural language to appropriate MCP tool calls
- Test interpretation accuracy with various command formats

## Phase 4: API Endpoint Implementation
### 4.1 Create Chat Endpoint
```python
# File: api/endpoints.py
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import Optional, List, Dict, Any

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[int] = None

class ToolCall(BaseModel):
    id: str
    function: Dict[str, Any]
    type: str

class MessageResponse(BaseModel):
    role: str
    content: str
    tool_calls: Optional[List[ToolCall]] = None

class ChatResponse(BaseModel):
    conversation_id: int
    response: str
    tool_calls: Optional[List[ToolCall]] = None
    messages: List[MessageResponse]

@router.post("/api/{user_id}/chat", response_model=ChatResponse)
async def chat_endpoint(user_id: str, request: ChatRequest):
    # Implementation of the full flow
    pass
```

### 4.2 Conversation History Logic Implementation
```python
# File: services/conversation_service.py
from sqlalchemy.orm import Session
from models.message import Message
from models.conversation import Conversation

def get_conversation_history(db: Session, conversation_id: int, user_id: str):
    """Fetch conversation history from database"""
    messages = db.query(Message).filter(
        Message.conversation_id == conversation_id,
        Message.user_id == user_id
    ).order_by(Message.timestamp).all()
    return messages

def build_agent_context(messages):
    """Build context for agent from conversation history"""
    context = []
    for msg in messages:
        context.append({"role": msg.role, "content": msg.content})
    return context
```

### 4.3 Message Storage Implementation
```python
# File: services/message_service.py
from sqlalchemy.orm import Session
from models.message import Message

def store_user_message(db: Session, conversation_id: int, user_id: str, content: str):
    """Store user message in database"""
    message = Message(
        conversation_id=conversation_id,
        user_id=user_id,
        role="user",
        content=content
    )
    db.add(message)
    db.commit()
    db.refresh(message)
    return message

def store_assistant_message(db: Session, conversation_id: int, user_id: str, content: str, tool_calls=None):
    """Store assistant message in database"""
    message = Message(
        conversation_id=conversation_id,
        user_id=user_id,
        role="assistant",
        content=content,
        tool_calls=tool_calls
    )
    db.add(message)
    db.commit()
    db.refresh(message)
    return message
```

## Phase 5: Full Flow Implementation
### 5.1 Complete Chat Endpoint Implementation
```python
# File: api/endpoints.py (continued)
@router.post("/api/{user_id}/chat", response_model=ChatResponse)
async def chat_endpoint(user_id: str, request: ChatRequest):
    # 1. Validate user authentication
    # 2. Fetch conversation history from DB if conversation_id provided
    # 3. Build agent context with history
    # 4. Store user message in DB
    # 5. Run agent with context
    # 6. Execute MCP tool calls returned by agent
    # 7. Store assistant message in DB
    # 8. Return response with tool_calls array
    
    # Implementation details:
    # - Create new conversation if none provided
    # - Fetch existing conversation history
    # - Build thread with conversation history
    # - Run assistant on user message
    # - Process any tool calls
    # - Return structured response
```

## Phase 6: User Isolation Implementation
### 6.1 Database Query Filtering
- Ensure all database queries filter by user_id
- Implement row-level security where possible
- Add validation in all MCP tools to verify user ownership

### 6.2 MCP Tool User Validation
```python
# File: mcp_server/tools.py (enhanced)
def validate_user_access(task_id: int, user_id: str, db_session) -> bool:
    """Validate that user has access to the specified task"""
    # Query task by ID and user_id
    # Return True if task exists and belongs to user
    pass
```

## Phase 7: Error Handling Implementation
### 7.1 MCP Tool Error Handling
- Implement try-catch blocks in all MCP tools
- Return standardized error responses
- Log errors for debugging

### 7.2 API Error Handling
- Create custom exception handlers
- Return user-friendly error messages
- Log detailed errors for debugging

## Implementation Timeline
- Week 1: Database setup and MCP server initialization
- Week 2: MCP tools implementation and testing
- Week 3: OpenAI agent configuration and API endpoint
- Week 4: Full integration, testing, and error handling
- Week 5: Performance optimization and documentation

## Success Criteria Implementation Verification
- [ ] MCP server exposes 5 tools (add/list/complete/delete/update) with proper JSON I/O
- [ ] OpenAI agent correctly interprets natural language and calls appropriate tools
- [ ] Chat endpoint returns properly formatted response with conversation_id, response, and tool_calls
- [ ] Conversation history is fetched from database and used to build agent context
- [ ] All messages are stored in database with correct roles
- [ ] Agent maintains context across multi-turn conversations
- [ ] User isolation is enforced through user_id validation in all operations
- [ ] Error handling gracefully manages invalid tasks and tool failures