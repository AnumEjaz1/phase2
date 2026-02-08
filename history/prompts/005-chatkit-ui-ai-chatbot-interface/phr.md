# Prompt History Record (PHR): ChatKit UI for AI Chatbot Interface

**Spec ID**: 005  
**Date Created**: February 8, 2026  
**Status**: Active  

## Original Request

Generate in spec folder as created 004 name it similarly 005 spec. Specify ChatKit UI for AI Chatbot Interface. Target audience: Frontend developers implementing OpenAI ChatKit with chat API integration. Focus: Chat interface, conversation display, message streaming, Better Auth integration. 

Success criteria:
- ChatKit UI displays conversation history and new messages
- Users can send natural language messages to chat endpoint
- Responses from POST /api/{user_id}/chat displayed in chat interface
- Conversation persists across page reloads
- Better Auth token included in chat API requests
- Loading states and error messages shown

Constraints:
- Stack: OpenAI ChatKit, Next.js 16+ (App Router), TypeScript, Better Auth
- API: POST /api/{user_id}/chat with {conversation_id, message}
- Authentication: JWT token in Authorization header
- Timeline: After Spec 4 (MCP & Agent)

Not building:
- MCP tools or agent logic (Spec 4)
- Voice input or audio responses
- Multi-user chat or sharing
- Advanced chat features (markdown, code highlighting)

## Implementation Context

This specification builds upon the previous MCP Server & AI Agent implementation (Spec 004). The frontend will consume the chat API endpoints that were established in the backend implementation. The focus is on creating a seamless user experience that integrates with the authentication system and properly handles real-time messaging.

## Technical Specifications

### Frontend Stack
- OpenAI ChatKit components
- Next.js 16+ with App Router
- TypeScript for type safety
- Better Auth for authentication management

### API Integration
- Endpoint: POST /api/{user_id}/chat
- Request body: {conversation_id, message}
- Headers: Authorization: Bearer {jwt_token}
- Response: Streamed AI response

### User Interface Components
- Chat message display area
- Message input field with send button
- Conversation history panel
- Loading indicators
- Error display areas
- User authentication status display

## Expected Deliverables

1. Chat interface component using OpenAI ChatKit
2. Conversation history management
3. Real-time message streaming display
4. Authentication token integration
5. Local storage for conversation persistence
6. Loading and error state handling
7. Proper TypeScript typing for all components
8. Integration with Better Auth session management

## Success Metrics

- Messages sent and received successfully
- Authentication tokens properly included in requests
- Conversation history persists across sessions
- Real-time streaming functionality works
- Error handling displays appropriately
- Loading states provide user feedback