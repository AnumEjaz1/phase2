<!-- SYNC IMPACT REPORT:
Version change: 1.0.0 → 1.1.0
Modified principles: None (new principles added)
Added sections: Key Standards and Technical Requirements, Development Constraints and Success Criteria
Removed sections: None
Templates requiring updates: ✅ .specify/templates/plan-template.md, ✅ .specify/templates/spec-template.md, ✅ .specify/templates/tasks-template.md, ⚠️ .specify/templates/commands/*.md (need to check for outdated references)
Follow-up TODOs: None
-->
# Todo Full-Stack Web Application Constitution

## Core Principles

### Security through JWT authentication and user isolation
All API endpoints require JWT token authentication for access control. User data must be isolated by user_id from JWT token to prevent unauthorized access. Authentication follows Better Auth with HS256 algorithm and proper token validation.

### Type safety across database, API, and frontend
SQLModel provides type-safe database operations with strict schema validation. FastAPI uses Pydantic models for request/response validation. TypeScript ensures type safety across frontend components and API interactions.

### API-first design with RESTful conventions
All API endpoints follow RESTful conventions with proper HTTP methods and status codes. Endpoints are designed before implementation with clear contract definitions. API-first approach ensures consistent interface design across services.

### Responsive UI (mobile-first approach)
Frontend design follows mobile-first responsive principles with progressive enhancement. All UI components must work across mobile, tablet, and desktop screen sizes. User experience is optimized for mobile devices first.

### Secure JWT token management and validation
JWT tokens use HS256 algorithm with 7-day expiration and shared BETTER_AUTH_SECRET. Tokens are validated on every request with proper error handling. Passwords use bcrypt with cost factor 12 for secure hashing.

### Data persistence and integrity
Neon Serverless PostgreSQL provides persistent storage with UUID primary keys and indexed foreign keys. CASCADE deletes ensure referential integrity. All database operations are properly validated and sanitized.

## Key Standards and Technical Requirements

JWT: HS256 algorithm, 7-day expiration, shared BETTER_AUTH_SECRET. Passwords: bcrypt with cost factor 12. API status codes: 200/201/400/401/403/404/500. Database: UUID primary keys, indexed foreign keys, CASCADE deletes. Code coverage: 80% backend, 70% frontend. All secrets in .env files. Rate limiting: 5 auth requests per 15 min, 100 API requests per min.

## Development Constraints and Success Criteria

Stack: Next.js 16+ (App Router), FastAPI, SQLModel, Neon PostgreSQL, Better Auth. User isolation: All queries filtered by user_id from JWT token. CORS: Whitelist Next.js origin only (no wildcard). Password: Min 8 chars (uppercase, lowercase, number, special char). Success criteria: Users can signup, signin, and receive JWT tokens. Full CRUD operations on todos with user isolation enforced. Responsive UI works on mobile/tablet/desktop. All tests pass (unit, integration, E2E). API p95 latency < 500ms. Zero hardcoded secrets.

## Governance

All implementations must comply with the stated principles and constraints. Code reviews verify adherence to security, type safety, and architectural requirements. Breaking changes to API contracts require proper versioning. All secrets must be stored in .env files and never committed to source control.

**Version**: 1.1.0 | **Ratified**: 2026-01-18 | **Last Amended**: 2026-01-18