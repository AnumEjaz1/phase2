---
name: auth-skill
description: Implement secure authentication systems with signup, signin, password hashing, JWT tokens, and Better Auth integration.
---

# Authentication System Skill

## Instructions

1. **User Registration (Signup)**
   - Collect email/username and password
   - Validate input data
   - Hash passwords before storing
   - Prevent duplicate accounts

2. **User Login (Signin)**
   - Verify credentials securely
   - Compare hashed passwords
   - Handle invalid login attempts
   - Return authentication token on success

3. **Password Security**
   - Use strong hashing algorithms (bcrypt / argon2)
   - Add salt to passwords
   - Never store plain text passwords
   - Implement password reset flow

4. **JWT Authentication**
   - Generate JWT tokens after login
   - Include user ID and role in payload
   - Set token expiration time
   - Verify token on protected routes

5. **Better Auth Integration**
   - Configure Better Auth provider
   - Enable session management
   - Support email/password authentication
   - Optional social login support

## Best Practices
- Always hash passwords
- Use HTTPS in production
- Store JWT secrets securely
- Short-lived access tokens
- Refresh tokens for long sessions
- Protect routes with middleware
- Follow least-privilege access

## Example Structure
```js
// Signup
app.post("/signup", async (req, res) => {
  const hashedPassword = await bcrypt.hash(req.body.password, 10);
  // save user
});

// Signin
app.post("/signin", async (req, res) => {
  const token = jwt.sign({ userId }, process.env.JWT_SECRET, {
    expiresIn: "1h",
  });
  res.json({ token });
});

// Protected Route
app.get("/dashboard", verifyJWT, (req, res) => {
  res.send("Welcome to dashboard");
});
