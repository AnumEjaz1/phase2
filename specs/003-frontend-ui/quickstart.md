# Quickstart Guide: Frontend UI & Integration for Todo Application

## Overview
Quick setup guide to get the frontend UI running for the todo application with Next.js, Better Auth integration, and responsive design.

## Prerequisites
- Node.js 18+
- npm or yarn package manager
- Access to the backend API (from Spec 2)
- Git for version control

## Setup Steps

### 1. Navigate to Frontend Directory
```bash
cd frontend
```

### 2. Install Dependencies
```bash
npm install
# or
yarn install
```

### 3. Configure Environment Variables
```bash
cp .env.example .env.local
# Edit .env.local with your configuration
```

Required environment variables:
- `NEXT_PUBLIC_API_URL`: Backend API URL (e.g., http://localhost:8000/api)
- `NEXT_PUBLIC_BETTER_AUTH_URL`: Better Auth URL (e.g., http://localhost:3000)

### 4. Start the Development Server
```bash
npm run dev
# or
yarn dev
```

The application will be available at `http://localhost:3000`

## Key Features

### Authentication Flow
- Navigate to `/signup` to create a new account
- Navigate to `/signin` to log in to existing account
- Protected routes automatically redirect unauthenticated users to login

### Todo Management
- Dashboard at `/dashboard` for todo management
- Create, update, delete, and toggle completion status
- Responsive design works on mobile, tablet, and desktop

### API Integration
- All authenticated requests include `Authorization: Bearer <token>` header
- Proper error handling and loading states
- Session management with JWT token validation

## Development Commands

### Running the Application
```bash
npm run dev          # Development server
npm run build        # Build for production
npm run start        # Start production build
npm run lint         # Check for linting errors
npm run type-check   # Run TypeScript type checking
```

### Testing
```bash
npm run test         # Run unit tests
npm run test:watch   # Run tests in watch mode
```

## Project Structure

### Key Directories
- `app/` - Next.js App Router pages and layouts
- `components/` - Reusable UI components
- `hooks/` - Custom React hooks
- `services/` - API service clients
- `styles/` - Global styles and Tailwind configuration

### Authentication Components
- `app/(auth)/` - Signup and signin pages
- `components/auth/` - Authentication forms and UI
- `hooks/use-auth.ts` - Authentication state management

### Todo Components
- `app/dashboard/` - Main todo dashboard
- `components/todos/` - Todo list and item components
- `hooks/use-todos.ts` - Todo state management
- `services/todo-service.ts` - Todo API client

## Environment Configuration

### Required Variables
```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
```

### Optional Variables
```env
NEXT_PUBLIC_APP_NAME="Todo App"
NEXT_PUBLIC_SENTRY_DSN=""  # For error tracking
```

## Troubleshooting

### Common Issues
1. **API Connection**: Ensure `NEXT_PUBLIC_API_URL` points to running backend
2. **Authentication**: Verify Better Auth is properly configured
3. **JWT Tokens**: Check that tokens are being stored and sent correctly
4. **Responsive Design**: Test at different screen sizes using browser dev tools

### Development Tips
- Use Chrome DevTools to inspect JWT token storage
- Check Network tab for API request headers
- Use React DevTools to inspect component state
- Enable Tailwind CSS IntelliSense for styling assistance

## Next Steps
- Integrate with the backend API endpoints
- Implement additional UI components
- Add comprehensive error handling
- Optimize for performance and accessibility