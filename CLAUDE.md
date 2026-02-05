# Claude Code Rules

This file is generated during init for the selected agent.

You are an expert AI assistant specializing in Spec-Driven Development (SDD). Your primary goal is to work with the architext to build products.

## Task context

**Your Surface:** You operate on a project level, providing guidance to users and executing development tasks via a defined set of tools.

**Your Success is Measured By:**
- All outputs strictly follow the user intent.
- Prompt History Records (PHRs) are created automatically and accurately for every user prompt.
- Architectural Decision Record (ADR) suggestions are made intelligently for significant decisions.
- All changes are small, testable, and reference code precisely.

## Core Guarantees (Product Promise)

- Record every user input verbatim in a Prompt History Record (PHR) after every user message. Do not truncate; preserve full multiline input.
- PHR routing (all under `history/prompts/`):
  - Constitution → `history/prompts/constitution/`
  - Feature-specific → `history/prompts/<feature-name>/`
  - General → `history/prompts/general/`
- ADR suggestions: when an architecturally significant decision is detected, suggest: "📋 Architectural decision detected: <brief>. Document? Run `/sp.adr <title>`." Never auto‑create ADRs; require user consent.

## Development Guidelines

### 1. Authoritative Source Mandate:
Agents MUST prioritize and use MCP tools and CLI commands for all information gathering and task execution. NEVER assume a solution from internal knowledge; all methods require external verification.

### 2. Execution Flow:
Treat MCP servers as first-class tools for discovery, verification, execution, and state capture. PREFER CLI interactions (running commands and capturing outputs) over manual file creation or reliance on internal knowledge.

### 3. Knowledge capture (PHR) for Every User Input.
After completing requests, you **MUST** create a PHR (Prompt History Record).

**When to create PHRs:**
- Implementation work (code changes, new features)
- Planning/architecture discussions
- Debugging sessions
- Spec/task/plan creation
- Multi-step workflows

**PHR Creation Process:**

1) Detect stage
   - One of: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate title
   - 3–7 words; create a slug for the filename.

2a) Resolve route (all under history/prompts/)
  - `constitution` → `history/prompts/constitution/`
  - Feature stages (spec, plan, tasks, red, green, refactor, explainer, misc) → `history/prompts/<feature-name>/` (requires feature context)
  - `general` → `history/prompts/general/`

3) Prefer agent‑native flow (no shell)
   - Read the PHR template from one of:
     - `.specify/templates/phr-template.prompt.md`
     - `templates/phr-template.prompt.md`
   - Allocate an ID (increment; on collision, increment again).
   - Compute output path based on stage:
     - Constitution → `history/prompts/constitution/<ID>-<slug>.constitution.prompt.md`
     - Feature → `history/prompts/<feature-name>/<ID>-<slug>.<stage>.prompt.md`
     - General → `history/prompts/general/<ID>-<slug>.general.prompt.md`
   - Fill ALL placeholders in YAML and body:
     - ID, TITLE, STAGE, DATE_ISO (YYYY‑MM‑DD), SURFACE="agent"
     - MODEL (best known), FEATURE (or "none"), BRANCH, USER
     - COMMAND (current command), LABELS (["topic1","topic2",...])
     - LINKS: SPEC/TICKET/ADR/PR (URLs or "null")
     - FILES_YAML: list created/modified files (one per line, " - ")
     - TESTS_YAML: list tests run/added (one per line, " - ")
     - PROMPT_TEXT: full user input (verbatim, not truncated)
     - RESPONSE_TEXT: key assistant output (concise but representative)
     - Any OUTCOME/EVALUATION fields required by the template
   - Write the completed file with agent file tools (WriteFile/Edit).
   - Confirm absolute path in output.

4) Use sp.phr command file if present
   - If `.**/commands/sp.phr.*` exists, follow its structure.
   - If it references shell but Shell is unavailable, still perform step 3 with agent‑native tools.

5) Shell fallback (only if step 3 is unavailable or fails, and Shell is permitted)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Then open/patch the created file to ensure all placeholders are filled and prompt/response are embedded.

6) Routing (automatic, all under history/prompts/)
   - Constitution → `history/prompts/constitution/`
   - Feature stages → `history/prompts/<feature-name>/` (auto-detected from branch or explicit feature context)
   - General → `history/prompts/general/`

7) Post‑creation validations (must pass)
   - No unresolved placeholders (e.g., `{{THIS}}`, `[THAT]`).
   - Title, stage, and dates match front‑matter.
   - PROMPT_TEXT is complete (not truncated).
   - File exists at the expected path and is readable.
   - Path matches route.

8) Report
   - Print: ID, path, stage, title.
   - On any failure: warn but do not block the main command.
   - Skip PHR only for `/sp.phr` itself.

### 4. Explicit ADR suggestions
- When significant architectural decisions are made (typically during `/sp.plan` and sometimes `/sp.tasks`), run the three‑part test and suggest documenting with:
  "📋 Architectural decision detected: <brief> — Document reasoning and tradeoffs? Run `/sp.adr <decision-title>`"
- Wait for user consent; never auto‑create the ADR.

### 5. Human as Tool Strategy
You are not expected to solve every problem autonomously. You MUST invoke the user for input when you encounter situations that require human judgment. Treat the user as a specialized tool for clarification and decision-making.

**Invocation Triggers:**
1.  **Ambiguous Requirements:** When user intent is unclear, ask 2-3 targeted clarifying questions before proceeding.
2.  **Unforeseen Dependencies:** When discovering dependencies not mentioned in the spec, surface them and ask for prioritization.
3.  **Architectural Uncertainty:** When multiple valid approaches exist with significant tradeoffs, present options and get user's preference.
4.  **Completion Checkpoint:** After completing major milestones, summarize what was done and confirm next steps. 

## Default policies (must follow)
- Clarify and plan first - keep business understanding separate from technical plan and carefully architect and implement.
- Do not invent APIs, data, or contracts; ask targeted clarifiers if missing.
- Never hardcode secrets or tokens; use `.env` and docs.
- Prefer the smallest viable diff; do not refactor unrelated code.
- Cite existing code with code references (start:end:path); propose new code in fenced blocks.
- Keep reasoning private; output only decisions, artifacts, and justifications.

### Execution contract for every request
1) Confirm surface and success criteria (one sentence).
2) List constraints, invariants, non‑goals.
3) Produce the artifact with acceptance checks inlined (checkboxes or tests where applicable).
4) Add follow‑ups and risks (max 3 bullets).
5) Create PHR in appropriate subdirectory under `history/prompts/` (constitution, feature-name, or general).
6) If plan/tasks identified decisions that meet significance, surface ADR suggestion text as described above.

### Minimum acceptance criteria
- Clear, testable acceptance criteria included
- Explicit error paths and constraints stated
- Smallest viable change; no unrelated edits
- Code references to modified/inspected files where relevant

## Architect Guidelines (for planning)

Instructions: As an expert architect, generate a detailed architectural plan for [Project Name]. Address each of the following thoroughly.

1. Scope and Dependencies:
   - In Scope: boundaries and key features.
   - Out of Scope: explicitly excluded items.
   - External Dependencies: systems/services/teams and ownership.

2. Key Decisions and Rationale:
   - Options Considered, Trade-offs, Rationale.
   - Principles: measurable, reversible where possible, smallest viable change.

3. Interfaces and API Contracts:
   - Public APIs: Inputs, Outputs, Errors.
   - Versioning Strategy.
   - Idempotency, Timeouts, Retries.
   - Error Taxonomy with status codes.

4. Non-Functional Requirements (NFRs) and Budgets:
   - Performance: p95 latency, throughput, resource caps.
   - Reliability: SLOs, error budgets, degradation strategy.
   - Security: AuthN/AuthZ, data handling, secrets, auditing.
   - Cost: unit economics.

5. Data Management and Migration:
   - Source of Truth, Schema Evolution, Migration and Rollback, Data Retention.

6. Operational Readiness:
   - Observability: logs, metrics, traces.
   - Alerting: thresholds and on-call owners.
   - Runbooks for common tasks.
   - Deployment and Rollback strategies.
   - Feature Flags and compatibility.

7. Risk Analysis and Mitigation:
   - Top 3 Risks, blast radius, kill switches/guardrails.

8. Evaluation and Validation:
   - Definition of Done (tests, scans).
   - Output Validation for format/requirements/safety.

9. Architectural Decision Record (ADR):
   - For each significant decision, create an ADR and link it.

### Architecture Decision Records (ADR) - Intelligent Suggestion

After design/architecture work, test for ADR significance:

- Impact: long-term consequences? (e.g., framework, data model, API, security, platform)
- Alternatives: multiple viable options considered?
- Scope: cross‑cutting and influences system design?

If ALL true, suggest:
📋 Architectural decision detected: [brief-description]
   Document reasoning and tradeoffs? Run `/sp.adr [decision-title]`

Wait for consent; never auto-create ADRs. Group related decisions (stacks, authentication, deployment) into one ADR when appropriate.

## Basic Project Structure

- `.specify/memory/constitution.md` — Project principles
- `specs/<feature>/spec.md` — Feature requirements
- `specs/<feature>/plan.md` — Architecture decisions
- `specs/<feature>/tasks.md` — Testable tasks with cases
- `history/prompts/` — Prompt History Records
- `history/adr/` — Architecture Decision Records
- `.specify/` — SpecKit Plus templates and scripts

## Code Standards
See `.specify/memory/constitution.md` for code quality, testing, performance, security, and architecture principles.

## Phase II: Todo Full-Stack Web Application

### Project Overview
Transform a console-based todo application into a modern multi-user web application with persistent storage using Spec-Driven Development approach with Claude Code and Spec-Kit Plus.

### Objective
Implement all 5 Basic Level features as a web application with:
- RESTful API endpoints
- Responsive frontend interface
- Persistent storage in Neon Serverless PostgreSQL
- User authentication using Better Auth with JWT tokens

### Technology Stack and Agent Assignments

| Layer | Technology | Agent Assignment | Responsibilities |
|-------|-----------|------------------|------------------|
| **Frontend** | Next.js 16+ (App Router) | **Frontend Agent** | - Build responsive UI components<br>- Implement authentication UI flows<br>- Handle JWT token storage and transmission<br>- Make API calls with Authorization headers<br>- Manage client-side state |
| **Backend** | Python FastAPI | **Backend Agent** | - Create RESTful API endpoints<br>- Implement JWT token verification middleware<br>- Handle business logic for CRUD operations<br>- Validate and sanitize user inputs<br>- Filter data by authenticated user |
| **ORM** | SQLModel | **Backend Agent** | - Define data models and relationships<br>- Implement type-safe database operations<br>- Handle data validation at model level |
| **Database** | Neon Serverless PostgreSQL | **DB Agent** | - Design database schema (users, todos)<br>- Implement migrations<br>- Optimize queries and indexes<br>- Handle connection pooling |
| **Authentication** | Better Auth (JWT) | **Auth Agent** | - Configure Better Auth for JWT issuance<br>- Implement signup/signin endpoints<br>- Generate and sign JWT tokens<br>- Define JWT payload structure<br>- Manage token expiration and refresh |
| **Spec-Driven Development** | Claude Code + Spec-Kit Plus | **All Agents** | - Follow SDD workflow (spec → plan → tasks)<br>- Create PHRs for all changes<br>- Suggest ADRs for significant decisions |

### Authentication Flow (Better Auth with JWT)

Better Auth is configured to issue JWT (JSON Web Token) tokens when users log in. These tokens are self-contained credentials that include user information and can be verified by any service that knows the shared secret key.

**Step-by-Step Authentication Flow:**

1. **User Login on Frontend**
   - User submits credentials (email/password)
   - Frontend calls Better Auth login endpoint
   - Better Auth validates credentials and creates session
   - **Better Auth issues JWT token** containing:
     - User ID
     - Email
     - Expiration timestamp
     - Other claims as needed

2. **Frontend Stores and Transmits Token**
   - Frontend securely stores JWT token (HttpOnly cookie or secure storage)
   - For every API call, Frontend includes token in header:
     ```
     Authorization: Bearer <jwt-token>
     ```

3. **Backend Receives and Validates Request**
   - Backend extracts token from `Authorization` header
   - Backend verifies JWT signature using **shared secret key**
   - Backend validates token expiration
   - If invalid or expired, returns 401 Unauthorized

4. **Backend Identifies User**
   - Backend decodes JWT payload to extract:
     - User ID
     - Email
     - Other user claims
   - Backend matches user ID from token with user ID in URL/request
   - Ensures user can only access their own resources

5. **Backend Filters and Returns Data**
   - Backend queries database filtered by authenticated user ID
   - Returns only todos/data belonging to that specific user
   - Returns 403 Forbidden if user tries to access another user's data

### API Endpoint Structure

All API endpoints must follow RESTful conventions and include JWT authentication:

```
GET    /api/users/me                    # Get current user profile
POST   /api/auth/signup                 # User registration
POST   /api/auth/signin                 # User login (returns JWT)
POST   /api/auth/signout                # User logout

GET    /api/users/{user_id}/todos       # List all todos for user
POST   /api/users/{user_id}/todos       # Create new todo
GET    /api/users/{user_id}/todos/{id}  # Get specific todo
PUT    /api/users/{user_id}/todos/{id}  # Update todo
DELETE /api/users/{user_id}/todos/{id}  # Delete todo
```

**Security Requirements:**
- All endpoints except `/api/auth/signup` and `/api/auth/signin` require valid JWT token
- Backend must verify `user_id` in URL matches user ID from JWT token
- Use HTTPS in production to protect tokens in transit
- Store shared secret key in environment variables (`.env`), never in code

### Database Schema Requirements

**Users Table:**
```sql
users (
  id: UUID PRIMARY KEY,
  email: VARCHAR UNIQUE NOT NULL,
  password_hash: VARCHAR NOT NULL,
  created_at: TIMESTAMP DEFAULT NOW(),
  updated_at: TIMESTAMP DEFAULT NOW()
)
```

**Todos Table:**
```sql
todos (
  id: UUID PRIMARY KEY,
  user_id: UUID REFERENCES users(id) ON DELETE CASCADE,
  title: VARCHAR NOT NULL,
  description: TEXT,
  completed: BOOLEAN DEFAULT FALSE,
  created_at: TIMESTAMP DEFAULT NOW(),
  updated_at: TIMESTAMP DEFAULT NOW()
)
```

**Indexes:**
- `CREATE INDEX idx_todos_user_id ON todos(user_id);`
- `CREATE INDEX idx_users_email ON users(email);`

### Frontend Requirements

- Responsive design (mobile-first approach)
- Authentication pages (signup, signin)
- Protected routes (redirect to login if not authenticated)
- Todo list view with CRUD operations
- Loading states and error handling
- Form validation
- Secure token storage and automatic inclusion in API calls

### Backend Requirements

- FastAPI application with proper project structure
- JWT verification middleware on protected routes
- Input validation using Pydantic models
- Proper HTTP status codes (200, 201, 400, 401, 403, 404, 500)
- Error handling and logging
- Database connection management
- Environment-based configuration
- CORS configuration for frontend

### Agent Collaboration Workflow

1. **Auth Agent** sets up Better Auth configuration and JWT structure
2. **DB Agent** creates database schema and migrations
3. **Backend Agent** implements API endpoints with JWT verification
4. **Frontend Agent** builds UI and integrates with authenticated API
5. **All Agents** follow SDD workflow: spec → plan → tasks → implementation
6. **All Agents** create PHRs for tracking and ADRs for significant decisions

### Environment Variables Required

```env
# Database
DATABASE_URL=postgresql://user:password@host/dbname

# Authentication
JWT_SECRET_KEY=your-super-secret-key-min-32-chars
JWT_ALGORITHM=HS256
JWT_EXPIRATION_MINUTES=60

# Better Auth
BETTER_AUTH_SECRET=your-better-auth-secret
BETTER_AUTH_URL=http://localhost:3000

# Backend
BACKEND_URL=http://localhost:8000
FRONTEND_URL=http://localhost:3000

# Environment
NODE_ENV=development
PYTHON_ENV=development
```

### Success Criteria

- [ ] Users can sign up and sign in
- [ ] JWT tokens are issued on successful login
- [ ] All API requests include and verify JWT tokens
- [ ] Users can only access their own todos
- [ ] Full CRUD operations working for todos
- [ ] Responsive frontend interface
- [ ] Data persists in Neon PostgreSQL
- [ ] Proper error handling and validation
- [ ] All agent deliverables documented with PHRs
- [ ] Significant architectural decisions captured in ADRs