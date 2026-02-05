# Data Model: Backend API & Database Layer for Todo Application

## Entity: User

**Description**: Represents an individual account with unique identifier, authentication credentials, and account metadata stored in the database

**Fields**:
- `id`: UUID (Primary Key) - Unique identifier for the user
- `email`: String (Unique, Not Null) - User's email address for authentication
- `password_hash`: String (Not Null) - Hashed password using bcrypt with cost factor 12
- `created_at`: DateTime (Default: NOW()) - Timestamp when user account was created
- `updated_at`: DateTime (Default: NOW()) - Timestamp when user account was last updated

**Validation Rules**:
- Email must be a valid email format
- Email must be unique across all users
- Password must meet security requirements (min 8 chars, uppercase, lowercase, number, special char)
- Password_hash must be properly formatted bcrypt hash

**Relationships**:
- One-to-Many: User has many Tasks (via user_id foreign key)

## Entity: Task

**Description**: Represents a task item owned by a specific user, containing content data, completion status, timestamps, and proper foreign key relationship to the user entity

**Fields**:
- `id`: UUID (Primary Key) - Unique identifier for the task
- `user_id`: UUID (Foreign Key to users.id, Not Null) - Reference to the owning user
- `title`: String (Not Null) - Title of the task item
- `description`: Text (Optional) - Optional detailed description of the task
- `completed`: Boolean (Default: False) - Whether the task is completed
- `created_at`: DateTime (Default: NOW()) - Timestamp when task was created
- `updated_at`: DateTime (Default: NOW()) - Timestamp when task was last updated

**Validation Rules**:
- Title must not be empty
- User_id must reference an existing user
- Completed field must be boolean value
- Title length should be reasonable (e.g., max 255 characters)

**State Transitions**:
- `incomplete` → `completed`: When user marks task as done
- `completed` → `incomplete`: When user unmarks completed task

**Relationships**:
- Many-to-One: Task belongs to one User (via user_id foreign key)
- Cascade Behavior: Task deleted when owning User is deleted

## Database Schema

```sql
-- Users table
CREATE TABLE users (
    id UUID PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Tasks table
CREATE TABLE tasks (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id) ON DELETE CASCADE NOT NULL,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Indexes for performance
CREATE INDEX idx_tasks_user_id ON tasks(user_id);
CREATE INDEX idx_users_email ON users(email);
```

## API Data Contracts

### Task Creation Request (POST /api/{user_id}/tasks)
```json
{
  "title": "Complete project",
  "description": "Finish the todo application project",
  "completed": false
}
```

### Task Response (GET /api/{user_id}/tasks/{id})
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440001",
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Complete project",
  "description": "Finish the todo application project",
  "completed": false,
  "created_at": "2026-01-18T10:00:00Z",
  "updated_at": "2026-01-18T10:00:00Z"
}
```

### Task Update Request (PUT /api/{user_id}/tasks/{id})
```json
{
  "title": "Updated task title",
  "description": "Updated description",
  "completed": true
}
```

### Task Toggle Complete Request (PATCH /api/{user_id}/tasks/{id}/complete)
```json
{
  "completed": true
}
```

### Task List Response (GET /api/{user_id}/tasks)
```json
[
  {
    "id": "550e8400-e29b-41d4-a716-446655440001",
    "user_id": "550e8400-e29b-41d4-a716-446655440000",
    "title": "Complete project",
    "description": "Finish the todo application project",
    "completed": false,
    "created_at": "2026-01-18T10:00:00Z",
    "updated_at": "2026-01-18T10:00:00Z"
  }
]
```