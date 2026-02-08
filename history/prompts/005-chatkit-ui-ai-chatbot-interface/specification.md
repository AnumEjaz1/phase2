# Prompt History Record (PHR): ChatKit UI Architecture Plan

**Spec ID**: 005  
**Document Type**: Implementation Plan (sp.plan)  
**Date Created**: February 8, 2026  
**Status**: Active  

## Original Request

Generate in specs/005 this sp.plan ChatKit UI Architecture. Scope: OpenAI ChatKit integration, chat message display, conversation history, API client for POST /api/{user_id}/chat, JWT auth header injection. Dependencies: Spec 4 (chat endpoint), Spec 1 (Better Auth JWT), NEXT_PUBLIC_API_URL. Key Decisions: OpenAI ChatKit for UI, fetch API with Authorization Bearer token, conversation_id stored in component state, load history on mount. Flow: Load conversation history → display in ChatKit → user sends message → POST to /api/{user_id}/chat with JWT → display assistant response → update conversation state.

## Planning Context

This implementation plan defines the architecture for integrating OpenAI ChatKit with the existing backend infrastructure. The plan bridges the frontend UI components with the backend API endpoints established in Spec 4, while leveraging the authentication system from Spec 1.

## Architectural Scope

The plan encompasses:
- Integration of OpenAI ChatKit components into the Next.js application
- Implementation of chat message display with proper user/assistant differentiation
- Management of conversation history with persistence mechanisms
- Creation of an API client that properly handles the POST /api/{user_id}/chat endpoint
- Implementation of JWT authentication header injection for secure communication

## Dependency Chain

- **Backend API (Spec 4)**: Relies on the chat endpoint implementation for message processing
- **Authentication System (Spec 1)**: Leverages Better Auth JWT tokens for secure API communication
- **Environment Configuration**: Uses NEXT_PUBLIC_API_URL for dynamic API endpoint configuration
- **Frontend Framework**: Built on Next.js 16+ with App Router and TypeScript

## Technical Decisions Summary

- **UI Framework Choice**: OpenAI ChatKit selected for standardized chat interface components
- **API Communication**: Native fetch API with automatic JWT token injection in Authorization header
- **State Management**: Conversation ID maintained in component state for session continuity
- **Data Loading Strategy**: Conversation history loaded on component mount for immediate availability
- **Message Flow**: Defined unidirectional flow from user input to API to response display

## Implementation Flow

The planned flow ensures:
1. Initial loading of conversation history upon component initialization
2. Proper display of historical messages through ChatKit components
3. Seamless message sending with automatic authentication token inclusion
4. Real-time streaming of AI responses to the interface
5. Consistent state updates to maintain conversation continuity

## Success Validation Points

- Verification that conversation history loads correctly on mount
- Confirmation that JWT tokens are properly injected in all API requests
- Testing of real-time message streaming functionality
- Validation of error handling and fallback mechanisms
- Assessment of user experience and interface responsiveness

## Risk Considerations

- API endpoint availability from Spec 4 dependencies
- Authentication token validity and refresh mechanisms
- Network reliability for real-time streaming
- Cross-browser compatibility of ChatKit components
- Performance considerations with large conversation histories