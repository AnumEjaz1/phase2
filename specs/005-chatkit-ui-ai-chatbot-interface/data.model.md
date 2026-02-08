# Data Model: ChatKit UI for AI Chatbot Interface

**Spec**: 005  
**Created**: February 8, 2026  
**Status**: Ready for Development  

## Overview

This data model defines the structures used in the ChatKit UI for AI Chatbot Interface, including message entities, conversation structures, and API request/response formats. The model supports real-time chat functionality with proper authentication and conversation persistence.

## Core Entities

### User
Represents the authenticated user interacting with the chat interface.

```typescript
interface User {
  id: string;              // Unique identifier from Better Auth
  name?: string;           // User's display name
  email: string;           // User's email address
  avatar?: string;         // User's profile picture URL
  createdAt: Date;         // Account creation timestamp
  updatedAt: Date;         // Last update timestamp
}
```

### Message
Represents a single message in a conversation, either from user or assistant.

```typescript
interface Message {
  id: string;              // Unique message identifier
  conversationId: string;  // Reference to parent conversation
  sender: 'user' | 'assistant'; // Who sent the message
  content: string;         // The actual message content
  timestamp: Date;         // When the message was sent/received
  status: 'sent' | 'delivered' | 'error' | 'pending'; // Delivery status
  parentId?: string;       // Reference to parent message if part of thread
}
```

### Conversation
Represents a collection of messages between user and assistant.

```typescript
interface Conversation {
  id: string;              // Unique conversation identifier
  userId: string;          // Reference to the user who owns this conversation
  title: string;           // Auto-generated or user-defined title
  createdAt: Date;         // When the conversation was started
  updatedAt: Date;         // When the conversation was last updated
  messages: Message[];     // Array of messages in the conversation
  metadata?: Record<string, any>; // Additional conversation properties
}
```

## API Request/Response Models

### Chat Request Payload
Structure for sending messages to the chat API endpoint.

```typescript
interface ChatRequest {
  conversationId: string;  // ID of the conversation
  message: string;         // User's message content
  timestamp?: Date;        // Optional timestamp override
}
```

### Chat Response Payload
Structure for responses from the chat API endpoint.

```typescript
interface ChatResponse {
  conversationId: string;  // ID of the conversation
  response: string;        // AI's response content
  messageId: string;       // ID of the response message
  timestamp: Date;         // When the response was generated
  metadata?: {
    tokensUsed?: number;   // Number of tokens consumed
    model?: string;        // AI model used
    latency?: number;      // Processing time in ms
  };
}
```

### API Error Response
Standardized error response structure.

```typescript
interface APIErrorResponse {
  error: {
    code: string;          // Error code (e.g., "AUTH_ERROR", "RATE_LIMIT")
    message: string;       // Human-readable error message
    details?: any;         // Additional error details
  };
}
```

## Client-Side State Models

### Chat State
State structure managed by the ChatKit UI component.

```typescript
interface ChatState {
  conversationId: string | null;  // Current conversation ID
  messages: Message[];            // Current message history
  isLoading: boolean;             // Whether a request is in progress
  error: string | null;           // Any error messages
  user: User | null;              // Current authenticated user
  authToken: string | null;       // JWT token for API requests
}
```

### Local Storage Schema
Structure for persisting conversation data in browser storage.

```typescript
interface LocalStorageSchema {
  conversations: {
    [conversationId: string]: Conversation;
  };
  currentConversationId: string | null;
  lastActiveTimestamp: Date;
}
```

## Authentication Models

### JWT Token Payload
Structure of the JWT token from Better Auth.

```typescript
interface JWTPayload {
  jti: string;             // JWT ID
  sub: string;             // Subject (user ID)
  iat: number;             // Issued at timestamp
  exp: number;             // Expiration timestamp
  email: string;           // User's email
  name?: string;           // User's name
}
```

## Type Definitions for API Communication

### WebSocket Message (if implemented later)
Structure for real-time communication (future extension).

```typescript
interface WebSocketMessage {
  type: 'message' | 'typing' | 'connection' | 'error';
  payload: any;
  timestamp: Date;
}
```

## Relationships

- **User** 1 → * **Conversation**: One user can have many conversations
- **Conversation** 1 → * **Message**: One conversation contains many messages
- **Message** 1 → 1 **User** (via sender reference): Each message is linked to a user
- **Message** 1 → 1 **Conversation**: Each message belongs to one conversation

## Constraints and Validations

1. **Message Length**: Maximum 10,000 characters per message
2. **Conversation TTL**: Conversations auto-archive after 30 days of inactivity
3. **Rate Limiting**: Maximum 10 messages per minute per user
4. **Token Expiration**: JWT tokens must be refreshed before expiration
5. **Data Privacy**: All message content must be encrypted at rest

## Indexes for Performance

For database implementations:
- Conversation.userId (for quick user lookup)
- Message.conversationId (for conversation filtering)
- Message.timestamp (for chronological ordering)
- User.email (for authentication)