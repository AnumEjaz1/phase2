# Data Model: Todo Full-Stack Web Application with JWT Authentication

## Entity: User

**Description**: Represents an individual account with unique email, secure password hash, and account metadata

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
- One-to-Many: User has many Todos (via user_id foreign key)

## Entity: Todo

**Description**: Represents a task item owned by a specific user, containing title, optional description, completion status, and timestamps

**Fields**:
- `id`: UUID (Primary Key) - Unique identifier for the todo
- `user_id`: UUID (Foreign Key to users.id, Not Null) - Reference to the owning user
- `title`: String (Not Null) - Title of the todo item
- `description`: Text (Optional) - Optional detailed description of the todo
- `completed`: Boolean (Default: False) - Whether the todo is completed
- `created_at`: DateTime (Default: NOW()) - Timestamp when todo was created
- `updated_at`: DateTime (Default: NOW()) - Timestamp when todo was last updated

**Validation Rules**:
- Title must not be empty
- User_id must reference an existing user
- Completed field must be boolean value
- Title length should be reasonable (e.g., max 255 characters)

**State Transitions**:
- `incomplete` → `completed`: When user marks todo as done
- `completed` → `incomplete`: When user unmarks completed todo

**Relationships**:
- Many-to-One: Todo belongs to one User (via user_id foreign key)
- Cascade Behavior: Todo deleted when owning User is deleted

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

-- Todos table
CREATE TABLE todos (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id) ON DELETE CASCADE NOT NULL,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Indexes for performance
CREATE INDEX idx_todos_user_id ON todos(user_id);
CREATE INDEX idx_users_email ON users(email);
```

## API Data Contracts

### User Registration Request
```json
{
  "email": "user@example.com",
  "password": "SecurePassword123!"
}
```

### User Registration Response
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "user@example.com",
  "created_at": "2026-01-18T10:00:00Z"
}
```

### Todo Creation Request
```json
{
  "title": "Complete project",
  "description": "Finish the todo application project",
  "completed": false
}
```

### Todo Response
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