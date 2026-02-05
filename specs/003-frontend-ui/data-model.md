# Data Model: Frontend UI & Integration for Todo Application

## Entity: User Session

**Description**: Represents the authenticated state of a user with associated JWT token and permissions

**Fields**:
- `user_id`: string - Unique identifier for the authenticated user
- `email`: string - User's email address for display purposes
- `access_token`: string - JWT token for API authentication
- `expires_at`: Date - Timestamp when the token expires
- `is_authenticated`: boolean - Whether the user is currently authenticated

**Validation Rules**:
- `access_token` must be a valid JWT format
- `expires_at` must be in the future for valid sessions
- `user_id` must match the user_id in the JWT token payload

**State Transitions**:
- `unauthenticated` → `authenticated`: When user successfully signs in
- `authenticated` → `unauthenticated`: When user signs out or token expires

## Entity: Todo Item

**Description**: Represents a task with title, description, completion status, and user ownership displayed in the UI

**Fields**:
- `id`: string - Unique identifier for the todo item
- `user_id`: string - Reference to the owning user
- `title`: string - Title of the todo item (required)
- `description`: string - Optional detailed description of the todo
- `completed`: boolean - Whether the todo is completed (default: false)
- `created_at`: Date - Timestamp when todo was created
- `updated_at`: Date - Timestamp when todo was last updated

**Validation Rules**:
- `title` must not be empty
- `user_id` must match the authenticated user's ID
- `completed` field must be boolean value
- `title` length should be reasonable (e.g., max 255 characters)

**State Transitions**:
- `incomplete` → `completed`: When user marks todo as done
- `completed` → `incomplete`: When user unmarks completed todo

## API Data Contracts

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

## Component Interfaces

### Todo Form Props
```typescript
interface TodoFormProps {
  onSubmit: (todo: { title: string; description?: string; completed?: boolean }) => void;
  initialData?: TodoItem;
  onCancel?: () => void;
}
```

### Todo Item Props
```typescript
interface TodoItemProps {
  todo: TodoItem;
  onToggle: (todo: TodoItem) => void;
  onUpdate: (todo: TodoItem) => void;
  onDelete: (todoId: string) => void;
}
```

### Authentication Context Value
```typescript
interface AuthContextValue {
  user: UserSession | null;
  login: (credentials: { email: string; password: string }) => Promise<void>;
  logout: () => Promise<void>;
  isLoading: boolean;
  isAuthenticated: boolean;
}
```