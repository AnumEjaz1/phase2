# Todo Application API Documentation

## Overview
This is a full-stack todo application with JWT-based authentication that enables multi-user functionality with proper user isolation. Each user can only access their own todos.

## Technology Stack
- **Backend**: Python FastAPI
- **Frontend**: Next.js 16+ (App Router)
- **Database**: Neon Serverless PostgreSQL
- **ORM**: SQLModel
- **Authentication**: JWT tokens with custom implementation

## Authentication Flow

### 1. User Registration
- User sends email and password to `/api/auth/signup`
- Server creates user account and returns user details
- No JWT token is issued on signup (user must sign in)

### 2. User Login
- User sends email and password to `/api/auth/signin`
- Server validates credentials and issues JWT token
- Token is returned with `access_token` and `token_type` fields
- Client stores token (in localStorage in this implementation)

### 3. Token Usage
- Client includes JWT token in Authorization header for all protected requests
- Format: `Authorization: Bearer <jwt_token>`
- Server validates token and extracts user ID from payload

### 4. User Isolation
- All user-specific endpoints validate that the authenticated user ID matches the requested user ID
- This prevents users from accessing other users' data

## API Endpoints

### Authentication Endpoints

#### POST `/api/auth/signup`
Register a new user account.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "secure_password"
}
```

**Response (201 Created):**
```json
{
  "id": "uuid-string",
  "email": "user@example.com",
  "created_at": "2023-01-01T00:00:00"
}
```

**Errors:**
- 400: Invalid input
- 409: Email already exists
- 500: Server error

#### POST `/api/auth/signin`
Authenticate user and return JWT token.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "secure_password"
}
```

**Response (200 OK):**
```json
{
  "access_token": "jwt_token_string",
  "token_type": "bearer"
}
```

**Errors:**
- 400: Missing email or password
- 401: Invalid credentials
- 500: Server error

#### POST `/api/auth/signout`
Logout the current user.

**Headers:**
```
Authorization: Bearer <jwt_token>
```

**Response (200 OK):**
```json
{
  "detail": "Successfully logged out"
}
```

### User Endpoints

#### GET `/api/users/me`
Get the current authenticated user's profile.

**Headers:**
```
Authorization: Bearer <jwt_token>
```

**Response (200 OK):**
```json
{
  "id": "uuid-string",
  "email": "user@example.com",
  "created_at": "2023-01-01T00:00:00"
}
```

**Errors:**
- 401: Unauthorized
- 404: User not found

### Todo Endpoints

#### GET `/api/users/{user_id}/todos`
Get all todos for the specified user.

**Headers:**
```
Authorization: Bearer <jwt_token>
```

**Path Parameters:**
- `user_id`: The ID of the user whose todos to retrieve

**Response (200 OK):**
```json
[
  {
    "id": "uuid-string",
    "title": "Todo title",
    "description": "Todo description (optional)",
    "completed": false,
    "user_id": "uuid-string",
    "created_at": "2023-01-01T00:00:00",
    "updated_at": "2023-01-01T00:00:00"
  }
]
```

**Errors:**
- 401: Unauthorized
- 403: Access forbidden (user ID mismatch)
- 404: User not found

#### POST `/api/users/{user_id}/todos`
Create a new todo for the specified user.

**Headers:**
```
Authorization: Bearer <jwt_token>
```

**Path Parameters:**
- `user_id`: The ID of the user for whom to create the todo

**Request Body:**
```json
{
  "title": "Todo title",
  "description": "Todo description (optional)",
  "completed": false
}
```

**Response (201 Created):**
```json
{
  "id": "uuid-string",
  "title": "Todo title",
  "description": "Todo description (optional)",
  "completed": false,
  "user_id": "uuid-string",
  "created_at": "2023-01-01T00:00:00",
  "updated_at": "2023-01-01T00:00:00"
}
```

**Errors:**
- 400: Invalid input
- 401: Unauthorized
- 403: Access forbidden (user ID mismatch)
- 500: Server error

#### GET `/api/users/{user_id}/todos/{id}`
Get a specific todo by ID for the specified user.

**Headers:**
```
Authorization: Bearer <jwt_token>
```

**Path Parameters:**
- `user_id`: The ID of the user who owns the todo
- `id`: The ID of the todo to retrieve

**Response (200 OK):**
```json
{
  "id": "uuid-string",
  "title": "Todo title",
  "description": "Todo description (optional)",
  "completed": false,
  "user_id": "uuid-string",
  "created_at": "2023-01-01T00:00:00",
  "updated_at": "2023-01-01T00:00:00"
}
```

**Errors:**
- 401: Unauthorized
- 403: Access forbidden (user ID mismatch)
- 404: Todo not found or does not belong to user

#### PUT `/api/users/{user_id}/todos/{id}`
Update a specific todo by ID for the specified user.

**Headers:**
```
Authorization: Bearer <jwt_token>
```

**Path Parameters:**
- `user_id`: The ID of the user who owns the todo
- `id`: The ID of the todo to update

**Request Body:**
```json
{
  "title": "Updated todo title (optional)",
  "description": "Updated description (optional)",
  "completed": true (optional)
}
```

**Response (200 OK):**
```json
{
  "id": "uuid-string",
  "title": "Updated todo title",
  "description": "Updated description",
  "completed": true,
  "user_id": "uuid-string",
  "created_at": "2023-01-01T00:00:00",
  "updated_at": "2023-01-02T00:00:00"
}
```

**Errors:**
- 400: Invalid input
- 401: Unauthorized
- 403: Access forbidden (user ID mismatch)
- 404: Todo not found or does not belong to user

#### DELETE `/api/users/{user_id}/todos/{id}`
Delete a specific todo by ID for the specified user.

**Headers:**
```
Authorization: Bearer <jwt_token>
```

**Path Parameters:**
- `user_id`: The ID of the user who owns the todo
- `id`: The ID of the todo to delete

**Response (204 No Content):**
- Empty response body

**Errors:**
- 401: Unauthorized
- 403: Access forbidden (user ID mismatch)
- 404: Todo not found or does not belong to user

## Security Features

### JWT Token Validation
- All protected endpoints validate JWT tokens
- Tokens contain user ID in the `sub` claim
- Server rejects expired or malformed tokens

### User ID Verification
- All user-specific endpoints verify that the authenticated user ID matches the requested user ID
- Prevents unauthorized access to other users' data
- Returns 403 Forbidden if user IDs don't match

### Password Security
- Passwords are hashed using bcrypt
- Plain passwords are never stored in the database
- Secure password hashing follows industry standards

## Error Handling

### HTTP Status Codes
- `200 OK`: Successful request with response data
- `201 Created`: Resource successfully created
- `204 No Content`: Successful request with no response body
- `400 Bad Request`: Invalid request data
- `401 Unauthorized`: Invalid or missing authentication
- `403 Forbidden`: Access denied (user ID mismatch)
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error

## Database Schema

### Users Table
```sql
users (
  id: UUID PRIMARY KEY,
  email: VARCHAR UNIQUE NOT NULL,
  password_hash: VARCHAR NOT NULL,
  created_at: TIMESTAMP DEFAULT NOW(),
  updated_at: TIMESTAMP DEFAULT NOW()
)
```

### Todos Table
```sql
tasks (  -- Note: Table named "tasks" per implementation
  id: UUID PRIMARY KEY,
  user_id: UUID REFERENCES users(id) ON DELETE CASCADE,
  title: VARCHAR NOT NULL,
  description: TEXT,
  completed: BOOLEAN DEFAULT FALSE,
  created_at: TIMESTAMP DEFAULT NOW(),
  updated_at: TIMESTAMP DEFAULT NOW()
)
```

## Environment Variables

Required environment variables for the backend:

```env
# Database
DATABASE_URL=postgresql://user:password@host/dbname

# Authentication
JWT_SECRET_KEY=your-super-secret-key-min-32-chars
JWT_ALGORITHM=HS256
JWT_EXPIRATION_MINUTES=10080  # 7 days default

# Backend
BACKEND_URL=http://localhost:8000
FRONTEND_URL=http://localhost:3000

# Environment
PYTHON_ENV=development
```

## Frontend Integration

The frontend automatically:
- Stores JWT tokens in localStorage
- Includes Authorization headers in API requests
- Handles token expiration
- Implements protected routes
- Provides authentication UI flows