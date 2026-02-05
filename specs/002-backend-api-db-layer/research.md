# Research: Backend API & Database Layer for Todo Application

## Decision Log

### 1. Framework Choice: FastAPI
**Decision**: Use FastAPI for the backend framework
**Rationale**: FastAPI provides automatic API documentation (Swagger/OpenAPI), built-in validation with Pydantic, excellent performance, and strong async support. It's ideal for API-first development and has great ecosystem integration with SQLModel.

**Alternatives considered**:
- Flask: More mature but lacks automatic docs and Pydantic integration
- Django: Heavy framework when only API functionality needed
- Express.js: Would require switching to Node.js ecosystem

### 2. ORM Choice: SQLModel
**Decision**: Use SQLModel as the ORM
**Rationale**: SQLModel combines SQLAlchemy and Pydantic, providing type safety across database models and API schemas. It offers the power of SQLAlchemy with the validation benefits of Pydantic in a single package, reducing code duplication.

**Alternatives considered**:
- SQLAlchemy + Pydantic separately: More complex setup and potential type mismatches
- Tortoise ORM: Async-native but less mature ecosystem
- Peewee: Simpler but lacks advanced features needed for this project

### 3. Authentication: JWT with HS256
**Decision**: Implement JWT tokens with HS256 algorithm for stateless authentication
**Rationale**: JWT provides stateless authentication that works well in distributed systems. HS256 is widely supported, efficient, and sufficient for most applications. The token can carry user identity information directly.

**Alternatives considered**:
- Session-based authentication: Requires server-side state storage
- OAuth 2.0 with Bearer tokens: More complex for basic user authentication
- RS256: More secure but requires managing public/private key pairs

### 4. Database: Neon Serverless PostgreSQL
**Decision**: Use Neon Serverless PostgreSQL for the database
**Rationale**: Neon provides serverless PostgreSQL with auto-scaling, branching capabilities, and pay-per-use pricing. It's compatible with PostgreSQL and offers good performance for the target use case.

**Alternatives considered**:
- Standard PostgreSQL: Requires managing infrastructure and scaling
- SQLite: Simpler but lacks concurrency and advanced features
- MongoDB: NoSQL approach but loses relational benefits needed for user-todo relationships

### 5. Migrations: Alembic
**Decision**: Use Alembic for database migrations
**Rationale**: Alembic is the standard migration tool for SQLAlchemy/SQLModel ecosystems. It provides version control for database schemas, supports forward/backward migrations, and integrates well with the chosen stack.

**Alternatives considered**:
- Manual migrations: Error-prone and difficult to manage
- Django migrations: Not applicable to FastAPI/SQLModel stack
- Raw SQL scripts: Less flexible and harder to manage

### 6. API Design: REST with user_id in URL
**Decision**: Use RESTful API design with user_id in the URL path
**Rationale**: Placing user_id in the URL makes the API structure clear and allows for easy validation that the authenticated user matches the requested resource owner. This pattern is common in multi-tenant applications.

**API Contract**:
```
GET    /api/{user_id}/tasks           → List tasks
POST   /api/{user_id}/tasks           → Create task
GET    /api/{user_id}/tasks/{id}      → Get task
PUT    /api/{user_id}/tasks/{id}      → Update task
DELETE /api/{user_id}/tasks/{id}      → Delete task
PATCH  /api/{user_id}/tasks/{id}/complete → Toggle complete
```

**Alternatives considered**:
- Using query parameters: Less RESTful and harder to validate
- Hiding user_id in headers: Less transparent and harder to understand
- GraphQL: More flexible but adds complexity for this use case

### 7. JWT Validation: Dependency Injection Pattern
**Decision**: Use FastAPI's dependency injection for JWT validation
**Rationale**: This pattern allows for clean, testable code where authentication is explicitly handled at the endpoint level. It's easy to mock for testing and provides clear separation of concerns.

**Implementation**:
- Create a dependency that validates JWT and extracts user information
- Inject this dependency into protected endpoints
- Return 401 for invalid tokens, 403 for user mismatch

### 8. Error Handling: Standard HTTP Status Codes
**Decision**: Use standard HTTP status codes for all API responses
**Rationale**: Standard status codes provide clear semantics for API consumers and integrate well with HTTP clients and proxies.

**Error Mapping**:
- 400: Bad Request (validation errors)
- 401: Unauthorized (invalid/no token)
- 403: Forbidden (user mismatch)
- 404: Not Found (resource doesn't exist)
- 500: Internal Server Error (unexpected issues)

## Best Practices Applied

### Security
- Input validation using Pydantic models
- SQL injection prevention through parameterized queries (SQLModel/SQLAlchemy)
- JWT token validation with proper secret management
- User isolation through user_id validation

### Performance
- Connection pooling for database connections
- Proper indexing on frequently queried fields
- Efficient query patterns to avoid N+1 problems

### Maintainability
- Separation of concerns (models, services, API layers)
- Type safety throughout the application
- Comprehensive logging and error handling

## Integration Considerations

### With Spec 1 (Authentication)
- Share JWT secret between services
- Consistent token format and validation
- Common user identification approach

### With Spec 3 (Frontend)
- Clear API contract documentation
- CORS configuration for frontend domain
- Consistent error response format