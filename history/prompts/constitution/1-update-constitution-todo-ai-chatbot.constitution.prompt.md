---
id: 1
title: update-constitution-todo-ai-chatbot
stage: constitution
date: 2026-02-07
surface: agent
model: claude-sonnet-4-5-20250929
feature: todo-ai-chatbot
branch: main
user: FUJITSU
command: sp.constitution
labels: [constitution, ai-chatbot, todo-app]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - none
---

## Prompt

```
/sp.constitution

Project: Todo AI Chatbot - Natural Language Task Management

Core principles:
- Stateless server with database-persisted conversation state
- MCP tools as atomic operations for AI agent
- Natural language understanding for task management
- User isolation at agent and tool levels

Key standards:
- MCP tools: 5 operations (add/list/complete/delete/update) via Official MCP SDK
- Agent: OpenAI Agents SDK, stateless, fetches history from DB
- Chat API: POST /api/{user_id}/chat returns {conversation_id, response, tool_calls}
- Database: Task, Conversation, Message models with user_id foreign keys
- Tool format: JSON with task_id, status, title
- All tools require user_id parameter for isolation

Constraints:
- Stack: OpenAI ChatKit, FastAPI, OpenAI Agents SDK, Official MCP SDK, SQLModel, Neon PostgreSQL, Better Auth
- Stateless: No server-side session storage
- Timeline: After Phase II (Specs 1-3)

Success criteria:
- Agent understands natural language ("Add groceries", "Show pending")
- Conversation persists across server restarts
- User isolation enforced on all operations
- Graceful error handling with friendly messages
- Tool calls logged in database
```

## Response snapshot

Created a new constitution file for the Todo AI Chatbot project that reflects the requirements for a natural language task management system. The constitution includes four core principles:

1. Statelessness with persistent conversation history
2. MCP tools as atomic operations for AI agents
3. Natural language understanding for intuitive task management
4. User isolation at agent and tool levels

The file also defines technical requirements, development constraints, success criteria, and governance guidelines.

## Outcome

- ✅ Impact: Created new constitution file for Todo AI Chatbot project
- 🧪 Tests: none
- 📁 Files: .specify/memory/constitution.md
- 🔁 Next prompts: Plan implementation of the AI chatbot
- 🧠 Reflection: The constitution successfully captures the core principles and requirements for the AI-powered todo application

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin planning the AI chatbot implementation