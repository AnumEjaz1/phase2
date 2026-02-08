# Task List for 004-MCP Server & AI Agent

## Overview
Brief task breakdown for MCP server with 5 tools, OpenAI agent integration, and stateless chat endpoint with database-persisted conversations.

## Dependencies
- Spec 2 (Task model) - Complete before starting
- OpenAI API key - Available for integration
- Neon DB - Configured and accessible

## Task Breakdown

### Phase 1: Backend Implementation
1. **MCP Server Setup**
   - Install Official MCP SDK
   - Set up server with 5 tools (add/list/complete/delete/update)
   - Implement user validation in all tools

2. **OpenAI Agent Integration**
   - Create assistant with MCP tools
   - Configure natural language processing

### Phase 2: Database Implementation
3. **Conversation/Message Models**
   - Create Conversation and Message models with user isolation
   - Set up relationships and indexing

4. **Persistence Layer**
   - Implement conversation history storage
   - Add user isolation filters

### Phase 3: API Development
5. **Chat Endpoint**
   - Implement POST /api/{user_id}/chat
   - Add authentication and validation

6. **Conversation Flow**
   - Fetch history → build context → run agent → store response

## Success Criteria
- [ ] MCP server exposes 5 tools (add/list/complete/delete/update)
- [ ] OpenAI agent integrates with tools
- [ ] Chat endpoint POST /api/{user_id}/chat works
- [ ] Conversation history persisted with user isolation
- [ ] Stateless flow: fetch history → build context → run agent → store response