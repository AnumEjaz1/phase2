# Implementation Plan: Backend API & Database Layer for Todo Application

**Branch**: `002-backend-api-db-layer` | **Date**: 2026-01-18 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/002-backend-api-db-layer/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of backend API and database layer for the todo application with JWT-based authentication and user isolation. The system will consist of a FastAPI backend with JWT middleware for authentication, and a Neon PostgreSQL database with proper user-todo relationships. The system will enforce user isolation through JWT token validation and user_id matching on all API requests. Includes 6 REST endpoints, SQLModel ORM, Alembic migrations, and CORS configuration.

## Technical Context

**Language/Version**: Python 3.11, SQL (PostgreSQL dialect)
**Primary Dependencies**: FastAPI 0.104+, SQLModel 0.0.17+, Neon PostgreSQL driver, Alembic for migrations
**Storage**: Neon Serverless PostgreSQL with UUID primary keys and proper indexing
**Testing**: pytest for backend, SQLModel for database testing
**Target Platform**: Backend service for API consumption
**Performance Goals**: p95 < 500ms API latency, support for 1000+ concurrent users, 99.5% uptime
**Constraints**: JWT tokens with 7-day expiration, user data isolation by user_id from JWT, HTTPS required, < $10/month (Neon free tier)
**Scale/Scope**: Multi-user application supporting individual todo lists, initially targeting 10k users with potential for scaling
**Architecture**: FastAPI app with 6 REST endpoints, SQLModel ORM, JWT middleware, Neon PostgreSQL, Alembic migrations, CORS

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ Security through JWT authentication and user isolation: All API endpoints will require JWT token validation and user_id matching
- ✅ Type safety across database, API, and frontend: Using SQLModel for database, Pydantic for API
- ✅ API-first design with RESTful conventions: Following RESTful patterns with proper HTTP methods and status codes
- ✅ Secure JWT token management and validation: Using HS256 algorithm with 7-day expiration and proper validation
- ✅ Data persistence and integrity: Neon PostgreSQL with UUID primary keys, proper foreign keys, and CASCADE deletes
- ✅ Explicit JWT dependency injection: Per-endpoint validation for testability
- ✅ user_id in URL validation: Enables validation (token user_id must match URL user_id)

## Project Structure

### Documentation (this feature)

```text
specs/002-backend-api-db-layer/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── alembic/
│   ├── versions/
│   └── env.py
├── src/
│   ├── models/
│   │   ├── user.py
│   │   ├── todo.py
│   │   └── __init__.py
│   ├── services/
│   │   ├── auth.py
│   │   ├── user_service.py
│   │   ├── todo_service.py
│   │   └── __init__.py
│   ├── api/
│   │   ├── deps.py
│   │   ├── auth_router.py
│   │   ├── user_router.py
│   │   ├── todo_router.py
│   │   ├── schemas/
│   │   │   ├── todo_schemas.py
│   │   │   └── __init__.py
│   │   └── __init__.py
│   ├── core/
│   │   ├── config.py
│   │   ├── security.py
│   │   └── __init__.py
│   └── main.py
├── alembic.ini
└── tests/
    ├── unit/
    ├── integration/
    └── contract/
```

**Structure Decision**: Backend service structure to accommodate the specified stack (Python FastAPI with SQLModel and Neon PostgreSQL). Includes Alembic for database migrations and proper separation of concerns between data models, business logic, API schemas, and API endpoints while maintaining the ability to develop and test components independently.

## API Contracts

### Endpoints
```
GET    /api/{user_id}/tasks           → List tasks
POST   /api/{user_id}/tasks           → Create task
GET    /api/{user_id}/tasks/{id}      → Get task
PUT    /api/{user_id}/tasks/{id}      → Update task
DELETE /api/{user_id}/tasks/{id}      → Delete task
PATCH  /api/{user_id}/tasks/{id}/complete → Toggle complete
```

**Auth**: All endpoints require `Authorization: Bearer <token>`
**Validation**: user_id from token must match user_id in URL
**Errors**: 400 (bad input), 401 (no/bad token), 403 (user mismatch), 404 (not found), 500 (server error)

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| N/A | N/A | N/A |