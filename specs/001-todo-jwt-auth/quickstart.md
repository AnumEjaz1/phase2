# Quickstart Guide: Todo Full-Stack Web Application with JWT Authentication

## Overview
This guide will help you quickly set up and run the Todo Full-Stack Web Application with JWT Authentication. The application consists of a Next.js frontend and a FastAPI backend with Neon PostgreSQL database.

## Prerequisites
- Node.js 18+ for frontend development
- Python 3.11+ for backend development
- PostgreSQL client (for Neon PostgreSQL connection)
- Git for version control

## Environment Setup

### 1. Clone the repository
```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Set up backend (FastAPI)
```bash
cd backend
pip install poetry
poetry install
```

### 3. Set up frontend (Next.js)
```bash
cd frontend
npm install
```

## Environment Variables

Create `.env` files in both backend and frontend directories:

### Backend (.env)
```env
# Database
DATABASE_URL=postgresql://username:password@localhost:5432/todo_app

# Authentication
JWT_SECRET_KEY=your-super-secret-key-min-32-chars
JWT_ALGORITHM=HS256
JWT_EXPIRATION_MINUTES=10080  # 7 days

# Better Auth
BETTER_AUTH_SECRET=your-better-auth-secret
BETTER_AUTH_URL=http://localhost:3000

# Server
BACKEND_URL=http://localhost:8000
FRONTEND_URL=http://localhost:3000
```

### Frontend (.env.local)
```env
# Backend API
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api

# Better Auth
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
```

## Database Setup

### 1. Install Neon CLI (optional)
```bash
npm install -g @neondatabase/serverless
```

### 2. Run database migrations
```bash
cd backend
poetry run python -m src.core.migrations
```

## Running the Application

### 1. Start the backend server
```bash
cd backend
poetry run uvicorn src.main:app --reload --port 8000
```

### 2. Start the frontend server
```bash
cd frontend
npm run dev
```

### 3. Access the application
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- Backend API Docs: http://localhost:8000/docs

## Key Features Walkthrough

### 1. User Registration
- Navigate to `/auth/signup`
- Submit email and password to create an account
- Account is created in the database with bcrypt-hashed password

### 2. User Authentication
- Navigate to `/auth/signin`
- Enter credentials to receive JWT token
- Token is stored securely in the browser

### 3. Todo Management
- Once authenticated, navigate to `/dashboard`
- Create, read, update, and delete todos
- All operations are secured by JWT authentication

### 4. User Isolation
- Users can only access their own todos
- Backend validates user_id from JWT token against requested user_id
- Unauthorized access attempts return 403 Forbidden

## API Testing
The application includes comprehensive API contracts in the `contracts/` directory. You can test the API endpoints using the built-in Swagger UI at http://localhost:8000/docs.

## Troubleshooting

### Common Issues:
1. **Database Connection**: Ensure your Neon PostgreSQL connection string is correct
2. **JWT Validation**: Check that JWT_SECRET_KEY matches between frontend and backend
3. **CORS Errors**: Verify FRONTEND_URL matches your frontend origin
4. **Migration Issues**: Run migrations after setting up the database

### Reset Development:
```bash
# Clear all data and restart
cd backend
poetry run python -m src.core.reset_db
```

## Next Steps
1. Implement the complete authentication flow with Better Auth
2. Build the responsive UI components for todo management
3. Add additional validation and error handling
4. Write comprehensive tests for all components