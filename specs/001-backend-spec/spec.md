# Feature Specification: Phase II Todo Backend

**Feature Branch**: `001-backend-spec`
**Created**: 2026-01-26
**Status**: Draft
**Input**: User description: "You are Claude Code working in Spec-Kit Plus mode.

Create backend_spec for Phase II Todo Backend.

Follow these constraints:
- Stack: FastAPI, SQLModel, Neon PostgreSQL
- Auth: JWT issued by Better Auth (frontend)
- Backend only verifies JWT, does not manage sessions
- REST API only

Include:

1. Backend Scope
   - Responsibilities of backend
   - What backend must NOT do

2. API Endpoints Specification
   - GET /api/{user_id}/tasks
   - POST /api/{user_id}/tasks
   - GET /api/{user_id}/tasks/{id}
   - PUT /api/{user_id}/tasks/{id}
   - DELETE /api/{user_id}/tasks/{id}
   - PATCH /api/{user_id}/tasks/{id}/complete

3. Authentication Requirements
   - JWT verification required on every endpoint
   - Authorization header format
   - User matching rules

4. Data Model Requirements
   - Task fields
   - Required vs optional
   - Defaults

5. Non-Functional Requirements
   - Security
   - Scalability
   - Stateless backend

This file must describe WHAT the backend must do, not HOW."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Manage Personal Tasks (Priority: P1)

As a registered user, I want to create, view, update, and delete my personal tasks so that I can organize my daily activities effectively.

**Why this priority**: This is the core functionality of the todo app - users need to be able to manage their tasks to derive value from the application.

**Independent Test**: Can be fully tested by creating tasks, viewing them, updating them, and deleting them while ensuring that authentication and authorization are properly enforced.

**Acceptance Scenarios**:

1. **Given** I am a logged-in user with a valid JWT token, **When** I make a POST request to `/api/{my_user_id}/tasks` with valid task data, **Then** a new task is created and returned with a 201 status code
2. **Given** I have created tasks, **When** I make a GET request to `/api/{my_user_id}/tasks`, **Then** I receive a list of my tasks with a 200 status code

---

### User Story 2 - Toggle Task Completion Status (Priority: P2)

As a user, I want to mark my tasks as complete or incomplete so that I can track my progress and prioritize my work.

**Why this priority**: Task completion is a fundamental feature that enhances the utility of the todo app by allowing users to track progress.

**Independent Test**: Can be fully tested by toggling the completion status of tasks and verifying the change is persisted and reflected in subsequent queries.

**Acceptance Scenarios**:

1. **Given** I have a task in my account, **When** I make a PATCH request to `/api/{my_user_id}/tasks/{task_id}/complete` with a completion status, **Then** the task's completion status is updated and returned with a 200 status code

---

### User Story 3 - Secure Task Access (Priority: P3)

As a security-conscious user, I want to ensure that I can only access my own tasks and not other users' tasks, so that my personal information remains private.

**Why this priority**: Essential for multi-user application security and user trust.

**Independent Test**: Can be fully tested by attempting to access tasks with mismatched user IDs and verifying that unauthorized access is prevented.

**Acceptance Scenarios**:

1. **Given** I have a valid JWT token for user A, **When** I make a request to `/api/userB/tasks` where userB ≠ userA, **Then** I receive a 403 Forbidden response
2. **Given** I have an invalid or expired JWT token, **When** I make any API request, **Then** I receive a 401 Unauthorized response

---

### Edge Cases

- What happens when a user tries to access a task that doesn't exist? The system must return a 404 Not Found response.
- How does the system handle malformed JWT tokens? The system must return a 401 Unauthorized response.
- What happens when a user tries to update a task that belongs to another user? The system must return a 403 Forbidden response.
- How does the system handle requests with missing authorization headers? The system must return a 401 Unauthorized response.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST verify JWT tokens on every authenticated endpoint request
- **FR-002**: System MUST ensure the user_id in the URL path matches the user_id in the JWT token
- **FR-003**: System MUST allow users to retrieve their list of tasks via GET /api/{user_id}/tasks
- **FR-004**: System MUST allow users to create new tasks via POST /api/{user_id}/tasks
- **FR-005**: System MUST allow users to retrieve a specific task via GET /api/{user_id}/tasks/{id}
- **FR-006**: System MUST allow users to update a specific task via PUT /api/{user_id}/tasks/{id}
- **FR-007**: System MUST allow users to delete a specific task via DELETE /api/{user_id}/tasks/{id}
- **FR-008**: System MUST allow users to toggle task completion status via PATCH /api/{user_id}/tasks/{id}/complete
- **FR-009**: System MUST return 401 Unauthorized for requests with invalid/missing JWT tokens
- **FR-010**: System MUST return 403 Forbidden for requests where URL user_id doesn't match JWT user_id
- **FR-011**: System MUST only process requests for the authenticated user's own data
- **FR-012**: System MUST validate that task data conforms to required schema before processing

### Backend Scope

- **Backend Responsibilities**:
  - Verify JWT tokens provided in Authorization header
  - Validate that the user_id in URL path matches the user_id in JWT token
  - Perform CRUD operations on tasks for authenticated users
  - Enforce data isolation between users
  - Return appropriate HTTP status codes for all requests
  - Handle task data persistence in Neon PostgreSQL database

- **Backend MUST NOT**:
  - Issue or manage JWT tokens (handled by Better Auth in frontend)
  - Store or manage user sessions
  - Allow cross-user data access without explicit authorization
  - Handle user registration or login (authentication is frontend responsibility)

### Authentication Requirements

- **FR-013**: System MUST accept JWT tokens in Authorization header with format "Bearer {token}"
- **FR-014**: System MUST validate JWT signature using Better Auth public keys
- **FR-015**: System MUST extract user_id from JWT payload and compare with URL path user_id
- **FR-016**: System MUST reject requests with expired JWT tokens
- **FR-017**: System MUST return 401 for invalid JWT format or signature
- **FR-018**: System MUST return 403 when JWT user_id doesn't match URL user_id

### Data Model Requirements

- **FR-019**: Task entity MUST include id field (unique identifier)
- **FR-020**: Task entity MUST include title field (required string)
- **FR-021**: Task entity MUST include description field (optional string)
- **FR-022**: Task entity MUST include completed field (boolean, default: false)
- **FR-023**: Task entity MUST include user_id field (foreign key to user)
- **FR-024**: Task entity MUST include created_at timestamp (auto-generated)
- **FR-025**: Task entity MUST include updated_at timestamp (auto-updated)

### Non-Functional Requirements

- **FR-026**: System MUST be stateless (no server-side session storage)
- **FR-027**: System MUST handle concurrent requests without conflicts
- **FR-028**: System MUST validate all input data before processing
- **FR-029**: System MUST return consistent error responses for invalid requests
- **FR-030**: System MUST maintain data integrity during concurrent operations
- **FR-031**: System MUST provide appropriate response times under normal load

### Key Entities *(include if feature involves data)*

- **Task**: Represents a user's todo item with properties including id, title, description, completion status, user association, and timestamps
- **User**: Represents a system user with whom tasks are associated; referenced via user_id foreign key in Task entity

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can create, read, update, and delete their own tasks with 100% success rate when providing valid authentication
- **SC-002**: System rejects unauthorized access attempts to other users' tasks with 100% accuracy
- **SC-003**: Authentication verification occurs in under 100ms for 95% of requests
- **SC-004**: Task CRUD operations complete successfully within 500ms for 95% of requests under normal load
- **SC-005**: System maintains data isolation between users with zero cross-contamination incidents
- **SC-006**: API endpoints return appropriate HTTP status codes (200, 201, 401, 403, 404) consistently based on request validity