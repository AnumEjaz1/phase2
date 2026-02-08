# Todo AI Chatbot - Natural Language Task Management

## Project Overview
A stateless AI-powered chatbot that allows users to manage their tasks using natural language commands. The system integrates with MCP tools for task operations while maintaining conversation context across sessions.

## Core Principles
- Stateless architecture with database-persisted state
- MCP tools as atomic, reusable operations
- Natural language understanding for task operations
- Conversation context maintained across sessions
- User isolation enforced at agent and tool level

## Technical Stack
- Frontend: OpenAI ChatKit
- Backend: FastAPI
- AI Agent: OpenAI Agents SDK
- MCP Integration: Official MCP SDK with 5 tools
- Database: SQLModel with Neon PostgreSQL
- Authentication: Better Auth
- Architecture: Stateless server design

## System Architecture

### Database Models
```
Task:
- id (Primary Key)
- user_id (Foreign Key)
- title (String)
- description (Text, Optional)
- status (Enum: pending, completed, deleted)
- created_at (DateTime)
- updated_at (DateTime)

Conversation:
- id (Primary Key)
- user_id (Foreign Key)
- title (String, Optional)
- created_at (DateTime)
- updated_at (DateTime)

Message:
- id (Primary Key)
- conversation_id (Foreign Key)
- user_id (Foreign Key)
- role (Enum: user, assistant, tool)
- content (Text)
- timestamp (DateTime)
- tool_calls (JSON, Optional)
- tool_responses (JSON, Optional)
```

### MCP Tools Specification
1. **Add Task** (`add`)
   - Input: `{title: string, description?: string, user_id: string}`
   - Output: `{task_id: string, status: "success" | "error", title: string}`

2. **List Tasks** (`list`)
   - Input: `{user_id: string, status?: "all" | "pending" | "completed"}`
   - Output: `{tasks: Array<{task_id: string, title: string, status: string}>}`

3. **Complete Task** (`complete`)
   - Input: `{task_id: string, user_id: string}`
   - Output: `{task_id: string, status: "success" | "error", title: string}`

4. **Delete Task** (`delete`)
   - Input: `{task_id: string, user_id: string}`
   - Output: `{task_id: string, status: "success" | "error", title: string}`

5. **Update Task** (`update`)
   - Input: `{task_id: string, user_id: string, title?: string, description?: string}`
   - Output: `{task_id: string, status: "success" | "error", title: string}`

### API Endpoints
- `POST /api/{user_id}/chat` - Main chat endpoint for conversation
- Request body: `{message: string, conversation_id?: string}`
- Response: `{response: string, conversation_id: string, tool_calls?: array, messages: array}`

## Implementation Standards

### State Management
- Server maintains no in-memory state between requests
- All conversation context retrieved from database on each request
- Agent context rebuilt from conversation history for each interaction

### User Isolation
- Every tool call requires `user_id` parameter
- All database queries filtered by `user_id`
- MCP tools enforce user isolation at the application level

### Natural Language Processing
- OpenAI Agent interprets user intent from natural language input
- Agent selects appropriate MCP tools based on interpretation
- Error handling for unrecognized commands with user-friendly messages

### Data Persistence
- All conversations and messages stored in database
- Task operations logged with associated conversation context
- Conversation history preserved across server restarts

## Error Handling
- Invalid tool calls handled gracefully with informative messages
- Database connection failures caught and reported appropriately
- User authentication verified before processing requests
- MCP tool failures result in user-friendly error messages

## Success Criteria

### Functional Requirements
1. Agent understands natural language commands:
   - "Add buy groceries" → Creates new task
   - "Show pending tasks" → Lists incomplete tasks
   - "Complete task #1" → Marks task as completed
   - "Delete shopping list" → Removes specified task
   - "Update task #2 to 'buy milk'" → Modifies task title

2. MCP tools execute correctly with user isolation:
   - Tools properly authenticate user context
   - Operations restricted to user's own data
   - Tool responses formatted as specified

3. Conversation context persists:
   - History maintained across server restarts
   - Previous context available for follow-up questions
   - Conversations properly isolated between users

4. API functionality:
   - Chat endpoint returns responses with `tool_calls` array when appropriate
   - Conversation ID maintained across requests
   - Message history properly appended to agent context

5. Data integrity:
   - All tool operations stored in database
   - Conversation history accurately recorded
   - Task state changes properly reflected in database

### Non-functional Requirements
- Response time under 3 seconds for typical operations
- Support for concurrent users without data leakage
- Graceful degradation when MCP tools unavailable
- Proper logging for debugging and monitoring

## Development Phases
1. Database schema implementation
2. MCP tool development and integration
3. AI agent setup with natural language processing
4. API endpoint development
5. Frontend integration with OpenAI ChatKit
6. Testing and validation of user isolation
7. Performance optimization and error handling refinement