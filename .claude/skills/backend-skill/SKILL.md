---
name: backend-skill
description: Build backend systems by generating routes, handling requests and responses, and connecting to databases.
---

# Backend Development Skill

## Instructions

1. **Route Generation**
   - Define RESTful API endpoints
   - Organize routes by feature/module
   - Use proper HTTP methods (GET, POST, PUT, DELETE)
   - Apply route-level middleware

2. **Handle Requests & Responses**
   - Parse request body, params, and query
   - Validate incoming data
   - Return structured JSON responses
   - Handle success and error status codes

3. **Business Logic**
   - Separate controllers and services
   - Keep routes thin and clean
   - Reuse logic across endpoints
   - Handle edge cases gracefully

4. **Database Connection**
   - Configure database connection
   - Use environment variables for credentials
   - Handle connection errors
   - Perform CRUD operations securely

5. **Error Handling**
   - Centralized error handler
   - Meaningful error messages
   - Proper HTTP status codes
   - Avoid exposing internal errors

## Best Practices
- Follow MVC or modular architecture
- Keep routes predictable and consistent
- Validate all user input
- Use async/await for async operations
- Log errors for debugging
- Secure sensitive endpoints

## Example Structure
```js
// Route
app.get("/users", async (req, res) => {
  const users = await db.user.findMany();
  res.status(200).json(users);
});

// Create user
app.post("/users", async (req, res) => {
  const { email } = req.body;
  const use
