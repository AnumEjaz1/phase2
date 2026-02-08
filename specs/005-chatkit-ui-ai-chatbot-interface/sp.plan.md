# Implementation Plan: ChatKit UI Architecture

**Feature**: ChatKit UI for AI Chatbot Interface  
**Spec**: 005  
**Created**: February 8, 2026  
**Status**: Ready for Development  

## Scope

- OpenAI ChatKit integration for chat interface components
- Chat message display with proper formatting and styling
- Conversation history management and persistence
- API client for POST /api/{user_id}/chat with proper error handling
- JWT authentication header injection for all API requests
- Real-time message streaming and display

## Dependencies

- **Spec 4 (MCP Server & AI Agent)**: Provides the POST /api/{user_id}/chat endpoint
- **Spec 1 (Better Auth JWT)**: Supplies authentication tokens and user session management
- **Environment Variable**: NEXT_PUBLIC_API_URL for API endpoint configuration
- **Frontend Libraries**: OpenAI ChatKit, Next.js App Router, TypeScript

## Key Decisions

- **UI Framework**: OpenAI ChatKit components for consistent chat interface
- **API Client**: Native fetch API with Authorization Bearer token injection
- **State Management**: Conversation ID stored in component state for session tracking
- **History Loading**: Fetch conversation history on component mount
- **Authentication**: JWT token retrieved from Better Auth session and added to headers
- **Data Flow**: Unidirectional flow from user input → API → response display

## Implementation Flow

1. **Initialization Phase**:
   - Component mounts and retrieves user session from Better Auth
   - Fetch conversation history from API using user ID
   - Initialize ChatKit components with historical messages

2. **Message Sending Phase**:
   - User inputs message in ChatKit interface
   - Message is formatted with conversation_id and sent to POST /api/{user_id}/chat
   - JWT token is injected in Authorization header automatically

3. **Response Processing Phase**:
   - API response streams back from chat endpoint
   - Assistant response is displayed in real-time in ChatKit
   - Conversation state is updated with new message pair

4. **Persistence Phase**:
   - Conversation state maintained in component/local storage
   - State preserved across page reloads
   - Clean up on component unmount if needed

## Architecture Components

### Frontend Components
- **ChatInterface**: Main component integrating OpenAI ChatKit
- **AuthProvider**: Wrapper for Better Auth integration
- **ApiClient**: Service layer for API communication with JWT injection
- **ConversationManager**: State management for conversation history

### Data Flow
```
User Input → ApiClient → POST /api/{user_id}/chat (with JWT) → AI Response → ChatKit Display
```

### Security Layer
- JWT token retrieval from Better Auth session
- Automatic injection in Authorization header
- Token refresh handling if needed

## Technical Approach

1. **Setup Phase**:
   - Configure OpenAI ChatKit components in Next.js App Router
   - Integrate Better Auth for session management
   - Set up API client with JWT token injection

2. **History Loading**:
   - On component mount, fetch conversation history
   - Format messages for ChatKit compatibility
   - Initialize chat interface with historical context

3. **Real-time Messaging**:
   - Implement message sending with proper error handling
   - Stream AI responses in real-time
   - Update conversation state seamlessly

4. **Error Handling**:
   - Network error detection and user feedback
   - Authentication failure handling
   - Graceful degradation for offline scenarios

## Success Criteria

- [ ] Chat interface loads with conversation history on mount
- [ ] Messages send successfully to POST /api/{user_id}/chat endpoint
- [ ] JWT tokens properly injected in all API requests
- [ ] AI responses stream in real-time to the interface
- [ ] Conversation state persists across page reloads
- [ ] Error states handled gracefully with user feedback
- [ ] Authentication flows work seamlessly without interruption