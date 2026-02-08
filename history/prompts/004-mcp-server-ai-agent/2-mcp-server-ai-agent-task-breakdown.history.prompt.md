# 004-MCP Server & AI Agent - Task Breakdown

## Overview
Implementation of MCP server with 5 tools, OpenAI Agents SDK integration, and stateless chat endpoint with database-persisted conversations.

## Dependencies
- Spec 2 (Task model) - Complete before starting
- OpenAI API key - Available for integration
- Neon DB - Configured and accessible

## Task Breakdown

### Phase 1: Database Setup
1. **Create Conversation Model**
   - Define Conversation table with user_id, id, created_at, updated_at fields
   - Set up relationships with existing Task model from Spec 2
   - Add proper indexing for performance

2. **Create Message Model**
   - Define Message table with user_id, conversation_id, role, content, created_at fields
   - Establish foreign key relationships
   - Add fields for tool_calls and tool_responses as JSON

3. **Database Migration**
   - Create migration scripts for new tables
   - Test database schema creation
   - Verify foreign key constraints

### Phase 2: MCP Server Implementation
4. **Initialize MCP Server**
   - Install Official MCP SDK
   - Set up basic server structure
   - Configure server logging

5. **Implement add_task Tool**
   - Create function to add new tasks to database
   - Validate user_id and title parameters
   - Return proper JSON response format
   - Add error handling for invalid inputs

6. **Implement list_tasks Tool**
   - Create function to retrieve user's tasks
   - Support filtering by status (all/pending/completed/deleted)
   - Return properly formatted JSON response
   - Add user_id validation

7. **Implement complete_task Tool**
   - Create function to mark tasks as completed
   - Validate user_id and task ownership
   - Return success/error response
   - Add error handling for non-existent tasks

8. **Implement delete_task Tool**
   - Create function to mark tasks as deleted
   - Validate user_id and task ownership
   - Return proper response format
   - Add error handling

9. **Implement update_task Tool**
   - Create function to modify existing tasks
   - Validate user_id and task ownership
   - Support updating title and description
   - Return appropriate response

10. **MCP Server Testing**
    - Unit tests for each MCP tool
    - Integration tests for tool registration
    - Validation of user isolation

### Phase 3: OpenAI Agent Configuration
11. **Set Up OpenAI Assistant**
    - Create assistant using OpenAI Agents SDK
    - Configure assistant with MCP tools
    - Set up proper model (gpt-4-turbo or latest)

12. **Configure Natural Language Understanding**
    - Define how agent interprets commands like "Add buy milk"
    - Map natural language to appropriate MCP tools
    - Test interpretation accuracy

13. **Context Management Setup**
    - Configure how agent handles conversation history
    - Set up context preservation for multi-turn conversations
    - Test context continuity

### Phase 4: API Endpoint Development
14. **Create Chat Endpoint**
    - Implement POST /api/{user_id}/chat endpoint
    - Add authentication and user_id validation
    - Set up request/response validation

15. **Implement Conversation History Logic**
    - Fetch conversation history from database
    - Build agent context with history
    - Handle new conversation creation

16. **Message Storage Implementation**
    - Store user messages in database
    - Store assistant responses in database
    - Include tool_calls and tool_responses in storage

17. **Response Formatting**
    - Format responses with conversation_id
    - Include tool_calls array when applicable
    - Structure messages array properly

### Phase 5: State Management
18. **Implement Stateless Architecture**
    - Ensure no in-memory state between requests
    - Fetch conversation history on each request
    - Rebuild agent context from database

19. **Conversation Continuity**
    - Use conversation_id to maintain context
    - Load previous messages for continuity
    - Update conversation metadata appropriately

### Phase 6: Integration & Testing
20. **Full Flow Testing**
    - Test complete flow: receive message → fetch history → build context → store user msg → run agent → call MCP tools → store assistant msg → return response
    - Verify all MCP tools work with agent
    - Test natural language command interpretation

21. **User Isolation Validation**
    - Verify users can only access their own data
    - Test cross-user data isolation
    - Validate user_id checks in all operations

22. **Performance Testing**
    - Test response times under load
    - Verify database performance with conversation history
    - Optimize queries if needed

23. **Error Handling Testing**
    - Test graceful failure for invalid inputs
    - Verify proper error messages to users
    - Test MCP tool failure scenarios

### Phase 7: Documentation & Deployment
24. **API Documentation**
    - Document the /api/{user_id}/chat endpoint
    - Specify request/response formats
    - Include example usage

25. **Deployment Preparation**
    - Prepare deployment configuration
    - Set up environment variables
    - Create deployment scripts

## Success Criteria
- [ ] MCP server exposes 5 tools (add/list/complete/delete/update)
- [ ] OpenAI agent interprets natural language and calls appropriate MCP tools
- [ ] Chat endpoint POST /api/{user_id}/chat returns {conversation_id, response, tool_calls}
- [ ] Conversation history fetched from database and appended to agent context
- [ ] All messages stored in database (user and assistant roles)
- [ ] Agent handles multi-turn conversations with context
- [ ] User isolation enforced (user_id in all tool calls and DB queries)
- [ ] Graceful error handling for invalid tasks or tool failures