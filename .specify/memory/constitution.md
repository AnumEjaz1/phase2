<!-- SYNC IMPACT REPORT:
Version change: 1.0.0 → 1.0.0
Modified principles: None (new constitution created)
Added sections: All sections for Todo AI Chatbot project
Removed sections: None
Templates requiring updates: ⚠️ .specify/templates/plan-template.md, ⚠️ .specify/templates/spec-template.md, ⚠️ .specify/templates/tasks-template.md (may need updates for new project focus)
Follow-up TODOs: None
-->
# Todo AI Chatbot - Natural Language Task Management Constitution

## Core Principles

### Statelessness with persistent conversation history
The server maintains no session state, relying on database-persisted conversation state for continuity. All conversation history is stored in the database and retrieved as needed by the AI agent to maintain context across interactions.

### MCP tools as atomic operations for AI agents
MCP (Managed Control Plane) tools provide standardized atomic operations (add/list/complete/delete/update) through the Official MCP SDK. Each tool operation represents a single, indivisible task management action that the AI agent can execute.

### Natural language understanding for intuitive task management
The AI agent processes natural language inputs to understand user intentions for task management. The system interprets conversational commands like "Add groceries" or "Show pending tasks" and translates them into appropriate tool calls.

### User isolation at agent and tool levels
All operations enforce strict user isolation through user_id parameters at both the agent level and individual tool calls. Each user's data, conversations, and tasks are completely isolated from other users to ensure privacy and security.

## Key Standards and Technical Requirements

MCP SDK: Official MCP SDK with 5 operations (add/list/complete/delete/update). Agent: OpenAI Agents SDK, stateless architecture, fetches history from DB. API: POST /api/{user_id}/chat returning {conversation_id, response, tool_calls}. Database: Task, Conversation, Message models with user_id foreign keys. Tool format: JSON with task_id, status, title. Rate limiting: 100 chat requests per minute per user. All secrets stored in .env files.

## Development Constraints and Success Criteria

Stack: OpenAI ChatKit, FastAPI, OpenAI Agents SDK, Official MCP SDK, SQLModel, Neon PostgreSQL, Better Auth. Stateless: No server-side session storage allowed. Timeline: Must integrate with Phase II specifications. Success criteria: Agent understands natural language commands, conversation persists across server restarts, user isolation enforced on all operations, graceful error handling with friendly messages, tool calls logged in database.

## Governance

All implementations must comply with the stated principles and constraints. Code reviews verify adherence to statelessness, user isolation, and security requirements. Breaking changes to API contracts require proper versioning. All secrets must be stored in .env files and never committed to source control. Natural language processing capabilities must meet minimum accuracy thresholds for user command interpretation.

**Version**: 1.0.0 | **Ratified**: 2026-02-07 | **Last Amended**: 2026-02-07