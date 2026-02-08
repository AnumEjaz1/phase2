# MCP Server & AI Agent for Natural Language Task Management

## Target Audience
Backend developers implementing MCP tools and OpenAI Agents SDK integration

## Focus Areas
- Stateless AI agent implementation
- MCP tool server development
- Database conversation persistence
- Natural language understanding and processing

## System Overview
A stateless AI agent that connects to an MCP server with 5 task management tools. The system processes natural language commands, persists conversation history in a database, and enforces user isolation.

## Technical Stack
- Backend Framework: Python FastAPI
- AI Agent: OpenAI Agents SDK
- MCP Integration: Official MCP SDK
- Database ORM: SQLModel
- Database: Neon PostgreSQL
- Architecture: Stateless server design

## Database Schema

### Task Model
```python
class Task(SQLModel, table=True):
    id: int = Field(primary_key=True)
    user_id: str
    title: str
    description: Optional[str] = None
    status: str = Field(default="pending")  # "pending", "completed", "deleted"
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"onupdate": datetime.utcnow})
```

### Conversation Model
```python
class Conversation(SQLModel, table=True):
    id: int = Field(primary_key=True)
    user_id: str
    title: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"onupdate": datetime.utcnow})
```

### Message Model
```python
class Message(SQLModel, table=True):
    id: int = Field(primary_key=True)
    conversation_id: int
    user_id: str
    role: str  # "user", "assistant", "tool"
    content: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    tool_calls: Optional[dict] = None  # JSON for tool calls
    tool_responses: Optional[dict] = None  # JSON for tool responses
```

## MCP Tools Specification

### 1. add_task
- **Purpose**: Create a new task
- **Input**: `{"title": string, "description": string, "user_id": string}`
- **Output**: `{"task_id": integer, "status": "success" | "error", "title": string, "message": string}`
- **Validation**: Title is required, user_id must match authenticated user
- **Error Cases**: Invalid user_id, empty title, database errors

### 2. list_tasks
- **Purpose**: Retrieve user's tasks
- **Input**: `{"user_id": string, "status": "all" | "pending" | "completed" | "deleted"}`
- **Output**: `{"tasks": [{"task_id": integer, "title": string, "status": string, "description": string}], "count": integer}`
- **Validation**: user_id must match authenticated user
- **Error Cases**: Invalid user_id, invalid status parameter, database errors

### 3. complete_task
- **Purpose**: Mark a task as completed
- **Input**: `{"task_id": integer, "user_id": string}`
- **Output**: `{"task_id": integer, "status": "success" | "error", "title": string, "message": string}`
- **Validation**: Task exists and belongs to user, task is not already completed
- **Error Cases**: Task not found, unauthorized access, database errors

### 4. delete_task
- **Purpose**: Mark a task as deleted
- **Input**: `{"task_id": integer, "user_id": string}`
- **Output**: `{"task_id": integer, "status": "success" | "error", "title": string, "message": string}`
- **Validation**: Task exists and belongs to user
- **Error Cases**: Task not found, unauthorized access, database errors

### 5. update_task
- **Purpose**: Modify an existing task
- **Input**: `{"task_id": integer, "user_id": string, "title": string, "description": string}`
- **Output**: `{"task_id": integer, "status": "success" | "error", "title": string, "message": string}`
- **Validation**: Task exists and belongs to user, at least one field to update
- **Error Cases**: Task not found, unauthorized access, invalid fields, database errors

## MCP Server Implementation

### Server Setup
```python
from mcp.server import Server
from mcp.types import CallToolResult, TextContent, DoneResult

server = Server("todo-mcp-server")
```

### Tool Registration
Each tool must be registered with the server and include user_id validation:
- Validate user_id against authentication context
- Check user permissions for requested resource
- Return appropriate success/error responses

### Error Handling
- Standardized error responses with clear messages
- Logging for debugging and monitoring
- Graceful degradation when database unavailable

## OpenAI Agent Configuration

### Agent Setup
- Use OpenAI Assistants API to create a custom assistant
- Define tools in the assistant's tool configuration
- Configure model (recommended: gpt-4-turbo or latest)

### Natural Language Understanding
The agent should interpret commands like:
- "Add buy milk" → Calls `add_task` with title "buy milk"
- "Show pending tasks" → Calls `list_tasks` with status "pending"
- "Mark task 3 as done" → Calls `complete_task` with task_id 3
- "Delete grocery list" → Calls `delete_task` after identifying the task
- "Update task 2 to 'buy organic milk'" → Calls `update_task` with new title

### Context Management
- Fetch conversation history from database before processing
- Append new messages to conversation history
- Maintain context for multi-turn conversations

## API Endpoint Implementation

### Chat Endpoint
```
POST /api/{user_id}/chat
```

#### Request Body
```json
{
  "message": "string",
  "conversation_id": "integer (optional)"
}
```

#### Response Format
```json
{
  "conversation_id": "integer",
  "response": "string",
  "tool_calls": [
    {
      "id": "string",
      "function": {
        "name": "string",
        "arguments": "string (JSON)"
      },
      "type": "function"
    }
  ],
  "messages": [
    {
      "role": "assistant",
      "content": "string",
      "tool_calls": [...]
    }
  ]
}
```

#### Implementation Steps
1. Validate user authentication and user_id
2. Fetch conversation history from database (if conversation_id provided)
3. Build agent context with conversation history
4. Process user message with OpenAI agent
5. Execute any tool calls returned by agent
6. Store new messages in database
7. Return response with conversation context

## Statelessness Requirements

### Database Fetching
- On every request, fetch conversation history from database
- Reconstruct agent context from stored messages
- Do not maintain any server-side session state

### Conversation Continuity
- Use conversation_id to maintain context across requests
- Load previous messages to provide continuity
- Update conversation metadata (updated_at, title if needed)

## User Isolation Enforcement

### At Database Level
- All queries filtered by user_id
- Foreign key relationships enforce referential integrity
- Row-level security if available in database

### At Application Level
- Validate user_id in every tool call
- Check ownership before allowing operations
- Return generic error messages to prevent information disclosure

## Error Handling Strategy

### Invalid Tasks
- Return clear error messages without exposing system details
- Log invalid requests for debugging
- Suggest alternatives when possible

### Tool Failures
- Catch exceptions in tool implementations
- Return standardized error responses
- Maintain conversation flow despite individual tool failures

### Database Errors
- Implement retry logic for transient failures
- Return appropriate HTTP status codes
- Preserve user data integrity during errors

## Success Criteria Verification

### MCP Server
- [ ] All 5 tools exposed and functional
- [ ] Tools accept JSON input with user_id parameter
- [ ] Tools return properly formatted JSON responses
- [ ] Error cases handled gracefully

### AI Agent
- [ ] Interprets natural language commands correctly
- [ ] Calls appropriate tools based on user intent
- [ ] Handles multi-turn conversations with context
- [ ] Maintains conversation flow despite tool failures

### API Endpoint
- [ ] Returns conversation_id, response, and tool_calls as specified
- [ ] Fetches conversation history from database
- [ ] Stores all messages in database
- [ ] Enforces user isolation

### Data Persistence
- [ ] All messages stored with proper role assignment
- [ ] Conversation history maintained across requests
- [ ] Task operations reflected in database
- [ ] User data isolated properly

## Not Building
- ChatKit UI (handled in Spec 5)
- Real-time streaming (basic request/response only)
- Multi-user conversations or sharing
- Voice input or audio responses
- Task scheduling or reminders
- Advanced NLP features (sentiment analysis, etc.)

## Timeline
Complete after Spec 2 (Backend API)