# Data Model for Todo AI Chatbot - MCP Server & AI Agent

## Overview
This document describes the data models for the Todo AI Chatbot system, specifically for the MCP Server & AI Agent architecture.

## Entity Relationship Diagram
```
[User] 1--* [Conversation] 1--* [Message]
[User] 1--* [Task]
```

## Data Entities

### User
Represents a user of the system.

| Field | Type | Description |
|-------|------|-------------|
| user_id | String | Unique identifier for the user |
| created_at | DateTime | Timestamp when user account was created |
| updated_at | DateTime | Timestamp when user account was last updated |

### Task
Represents a task in the user's todo list.

| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Unique identifier for the task |
| user_id | String | Foreign key to User |
| title | String | Title of the task |
| description | String | Optional description of the task |
| status | String | Status of the task (pending, completed, deleted) |
| created_at | DateTime | Timestamp when task was created |
| updated_at | DateTime | Timestamp when task was last updated |

### Conversation
Represents a conversation between a user and the AI agent.

| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Unique identifier for the conversation |
| user_id | String | Foreign key to User |
| title | String | Optional title for the conversation |
| created_at | DateTime | Timestamp when conversation was started |
| updated_at | DateTime | Timestamp when conversation was last updated |

### Message
Represents a message in a conversation.

| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Unique identifier for the message |
| conversation_id | Integer | Foreign key to Conversation |
| user_id | String | Foreign key to User |
| role | String | Role of the message sender (user, assistant, tool) |
| content | String | Content of the message |
| timestamp | DateTime | Timestamp when message was created |
| tool_calls | JSON | Optional tool calls made in this message |
| tool_responses | JSON | Optional responses from tools |

## Relationships

### User ↔ Task
- One-to-many relationship
- A user can have many tasks
- Each task belongs to one user

### User ↔ Conversation
- One-to-many relationship
- A user can have many conversations
- Each conversation belongs to one user

### Conversation ↔ Message
- One-to-many relationship
- A conversation can have many messages
- Each message belongs to one conversation

## Constraints

### User Isolation
- All queries must be filtered by user_id to ensure data isolation
- Users can only access their own data

### Data Integrity
- Foreign key constraints must be enforced
- Required fields must not be null
- Status values must be one of the allowed values

## Indexes

### Task Table
- Index on (user_id, status) for efficient querying of user tasks by status
- Index on (user_id, created_at) for chronological ordering

### Conversation Table
- Index on (user_id, updated_at) for retrieving user conversations in chronological order

### Message Table
- Index on (conversation_id, timestamp) for chronological ordering of messages in a conversation
- Index on (user_id, conversation_id) for user-specific message queries

## API Data Flow

### Request/Response Objects

#### Chat Request
```json
{
  "message": "string",
  "conversation_id": "integer (optional)"
}
```

#### Chat Response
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
      "role": "string",
      "content": "string",
      "tool_calls": ["..."]
    }
  ]
}
```

## MCP Tool Data Formats

### add_task Tool
- Input: `{"title": string, "description": string, "user_id": string}`
- Output: `{"task_id": integer, "status": "success" | "error", "title": string, "message": string}`

### list_tasks Tool
- Input: `{"user_id": string, "status": "all" | "pending" | "completed" | "deleted"}`
- Output: `{"tasks": [{"task_id": integer, "title": string, "status": string, "description": string}], "count": integer}`

### complete_task Tool
- Input: `{"task_id": integer, "user_id": string}`
- Output: `{"task_id": integer, "status": "success" | "error", "title": string, "message": string}`

### delete_task Tool
- Input: `{"task_id": integer, "user_id": string}`
- Output: `{"task_id": integer, "status": "success" | "error", "title": string, "message": string}`

### update_task Tool
- Input: `{"task_id": integer, "user_id": string, "title": string, "description": string}`
- Output: `{"task_id": integer, "status": "success" | "error", "title": string, "message": string}`