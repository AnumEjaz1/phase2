# MCP Server & AI Agent Plan

- **Backend**: MCP server with 5 tools, OpenAI agent integration
- **API**: POST /api/{user_id}/chat with conversation persistence
- **DB**: Conversation/Message models with user isolation
- **Flow**: Fetch history → build context → run agent → store response