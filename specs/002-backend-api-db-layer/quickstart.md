# Quickstart Guide: Backend API & Database Layer for Todo Application

## Overview
Quick setup guide to get the backend API and database layer running for the todo application with JWT authentication and Neon PostgreSQL integration.

## Prerequisites
- Python 3.11+
- Poetry package manager
- Neon PostgreSQL account
- Node.js (for environment setup)

## Setup Steps

### 1. Clone and Navigate to Backend
```bash
cd backend
```

### 2. Install Dependencies
```bash
poetry install
```

### 3. Configure Environment Variables
```bash
cp .env.example .env
# Edit .env with your database URL and JWT secret
```

Required environment variables:
- `DATABASE_URL`: PostgreSQL connection string
- `JWT_SECRET_KEY`: Secret key for JWT signing (min 32 chars)
- `JWT_ALGORITHM`: Algorithm for JWT (default: HS256)
- `JWT_EXPIRATION_MINUTES`: Token expiration (default: 10080 for 7 days)

### 4. Run Database Migrations
```bash
# If using Alembic for migrations
poetry run alembic upgrade head
```

### 5. Start the Backend Server
```bash
poetry run python -m src.main
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Task Operations (6 endpoints as specified)
- `GET /api/{user_id}/tasks` - Get all tasks for user
- `POST /api/{user_id}/tasks` - Create new task
- `GET /api/{user_id}/tasks/{id}` - Get specific task
- `PUT /api/{user_id}/tasks/{id}` - Update task
- `DELETE /api/{user_id}/tasks/{id}` - Delete task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle task completion status

### Authentication Required
All endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer <your-jwt-token>
```

### Validation
- User ID in JWT token must match user ID in URL path
- Invalid tokens return 401, mismatched user IDs return 403

## Testing the API

### 1. Create a Task
```bash
curl -X POST http://localhost:8000/api/{user_id}/tasks \
  -H "Authorization: Bearer <valid-jwt-token>" \
  -H "Content-Type: application/json" \
  -d '{"title": "Test Task", "description": "A test task item", "completed": false}'
```

### 2. Get User's Tasks
```bash
curl -X GET http://localhost:8000/api/{user_id}/tasks \
  -H "Authorization: Bearer <valid-jwt-token>"
```

### 3. Toggle Task Completion
```bash
curl -X PATCH http://localhost:8000/api/{user_id}/tasks/{task_id}/complete \
  -H "Authorization: Bearer <valid-jwt-token>"
```

## Database Schema
The system uses Alembic migrations to manage the database schema:
- `users` table with id, email, password_hash, timestamps
- `tasks` table with id, user_id (foreign key), title, description, completed, timestamps
- Proper indexes on user_id fields for performance

## Configuration

### CORS Settings
The application is configured to allow requests from the frontend origin only.

### Performance Settings
- Connection pooling configured for database
- Query optimization for user-specific filtering
- Proper indexing for common query patterns

## Troubleshooting

### Common Issues
1. **Database Connection**: Ensure `DATABASE_URL` is correctly configured
2. **JWT Validation**: Verify the token is valid and not expired
3. **User ID Mismatch**: Ensure the user_id in URL matches the user_id in JWT token
4. **Migration Issues**: Run migrations to ensure schema is up to date

### Health Check
Visit `http://localhost:8000/health` to check if the server is running

## Development Commands

### Running Tests
```bash
poetry run pytest
```

### Generating New Migrations
```bash
poetry run alembic revision --autogenerate -m "Description of changes"
```

### Applying Migrations
```bash
poetry run alembic upgrade head
```

## Next Steps
- Integrate with the frontend application
- Monitor API performance and error rates
- Set up proper logging and alerting
- Scale database connections as needed