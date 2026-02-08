# Chat Assistant Backend

This is the backend implementation for the Chat Assistant with MCP server and OpenAI agent integration.

## Features

- MCP server with 5 tools (add/list/complete/delete/update)
- OpenAI agent integration for natural language processing
- Stateless architecture with database-persisted conversations
- User isolation enforced at all levels
- REST API endpoint for chat interactions
- Built-in chat interface for user interaction

## Architecture

The system follows a stateless architecture where:
1. Conversation history is fetched from the database on each request
2. Agent context is built from the conversation history
3. User messages are stored in the database
4. The agent processes the message and may call MCP tools
5. Assistant responses are stored in the database
6. Response is returned to the user

## Components

### MCP Server
- Implements 5 core tools: add_task, list_tasks, complete_task, delete_task, update_task
- Enforces user validation and isolation
- Returns standardized JSON responses

### Database Models
- Task: Represents user tasks with status tracking
- Conversation: Groups related messages together
- Message: Stores individual messages with role and content

### API Endpoints
- `POST /api/{user_id}/chat`: Main chat endpoint for user interactions

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Set up environment variables in `.env` file:
   ```
   DATABASE_URL=postgresql://user:password@localhost/chat_assistant
   OPENAI_API_KEY=your_openai_api_key
   ```
3. Run the application: `uvicorn main:app --reload`

## Environment Variables

- `DATABASE_URL`: Database connection string
- `OPENAI_API_KEY`: OpenAI API key for agent integration
- `NEON_DB_URL`: (Optional) Neon PostgreSQL URL if different from DATABASE_URL

## API Usage

Send a POST request to `/api/{user_id}/chat` with the following JSON body:

```json
{
  "message": "Add buy groceries to my tasks",
  "conversation_id": 12345
}
```

The `conversation_id` is optional. If not provided, a new conversation will be created.

## Error Handling

The system implements comprehensive error handling:
- Invalid user IDs are rejected
- Unauthorized access attempts are prevented
- Database errors are caught and handled gracefully
- MCP tool failures return appropriate error messages