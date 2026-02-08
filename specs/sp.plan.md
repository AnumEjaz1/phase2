# sp.plan: MCP Server & AI Agent Architecture

**Scope:** MCP server with 5 tools (add/list/complete/delete/update), OpenAI Agents SDK integration, POST /api/{user_id}/chat endpoint, Conversation/Message DB models, stateless agent fetches history from DB  
**Dependencies:** Spec 2 (Task model), OpenAI API key, Neon DB  
**Key Decisions:** Official MCP SDK for tools, stateless agent (no in-memory state), database-persisted conversations, OpenAI Agents SDK for NLU  
**Flow:** Receive message → fetch history → build context → store user msg → run agent → call MCP tools → store assistant msg → return response