# Implementation Plan: Phase II Todo Backend

**Branch**: `001-backend-spec` | **Date**: 2026-01-26 | **Spec**: [link](./spec.md)
**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of a FastAPI-based backend service for the Phase II Todo application that provides authenticated CRUD operations for user tasks. The backend will verify JWT tokens issued by Better Auth, enforce user data isolation, and persist task data in a Neon PostgreSQL database using SQLModel. The system will follow a stateless architecture with proper authentication-driven access control to ensure each user can only access their own tasks.

## Technical Context

**Language/Version**: Python 3.11
**Primary Dependencies**: FastAPI, SQLModel, Neon PostgreSQL driver, PyJWT, python-multipart
**Storage**: Neon PostgreSQL database accessed via SQLModel ORM
**Testing**: pytest for unit and integration testing
**Target Platform**: Linux server environment (containerizable)
**Project Type**: Web application backend (REST API service)
**Performance Goals**: Sub-100ms authentication verification, sub-500ms CRUD operations for 95% of requests
**Constraints**: Stateless operation (no server-side session storage), JWT token validation under 100ms, concurrent request handling
**Scale/Scope**: Multi-user support with data isolation, designed for 1000+ concurrent users

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Multi-User Data Isolation**: Implementation will ensure each user's tasks are completely isolated from others via user_id validation in all endpoints
- **Authentication-Driven Access Control**: All API endpoints will require valid JWT tokens with proper validation and user identity matching
- **Task Ownership and Lifecycle Management**: Users will only be able to create, read, update, and delete their own tasks through user_id verification
- **Secure API Communication**: JWT tokens will be validated with proper expiry handling and appropriate error responses (401/403)
- **Data Consistency and Integrity**: SQLModel will enforce referential integrity between users and tasks with proper foreign key relationships
- **Security Requirements**: All endpoints will require Authorization headers, JWT signature validation, and user_id matching between token and URL path

## Project Structure

### Documentation (this feature)

```text
specs/001-backend-spec/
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
├── main.py                 # FastAPI application entry point
├── db.py                   # Database connection and session management
├── models.py               # SQLModel definitions (Task, User)
├── auth/
│   ├── __init__.py
│   ├── jwt_handler.py      # JWT verification utilities
│   └── constants.py        # Auth-related constants
├── dependencies/
│   ├── __init__.py
│   └── auth_deps.py        # Authentication dependency functions
├── routes/
│   ├── __init__.py
│   └── tasks.py            # Task-related route handlers
├── utils/
│   ├── __init__.py
│   └── validators.py       # Data validation utilities
├── config/
│   ├── __init__.py
│   └── settings.py         # Application settings and configuration
└── tests/
    ├── conftest.py
    ├── test_auth.py
    ├── test_tasks.py
    └── fixtures/
```

## Phase 0: Research

### JWT Verification Flow
- **Decision**: Use FastAPI dependency injection with a JWT verification function that extracts and validates tokens from Authorization header
- **Rationale**: This approach centralizes authentication logic and integrates seamlessly with FastAPI's dependency system
- **Alternatives considered**: Middleware approach, decorator pattern - dependency injection offers better testability and composability

### Database Strategy
- **Decision**: Use SQLModel with async session management and Neon PostgreSQL connection pooling
- **Rationale**: SQLModel combines Pydantic validation with SQLAlchemy ORM capabilities, ideal for FastAPI applications
- **Alternatives considered**: Pure SQLAlchemy, Tortoise ORM - SQLModel offers the best balance of features and compatibility

### Request Lifecycle
- **Decision**: Implement a clear request flow: incoming request → auth validation → business logic → database operation → response
- **Rationale**: This maintains separation of concerns and ensures consistent authentication across all endpoints
- **Alternatives considered**: Mixed auth patterns - centralized approach ensures security compliance

## Phase 1: Design

### Data Model Requirements
- **Task Entity**: Will include id, title (required), description (optional), completed (boolean, default false), user_id (foreign key), created_at, updated_at
- **Validation**: All fields will have appropriate Pydantic validators to ensure data integrity
- **Relationships**: Proper foreign key constraint between Task.user_id and User.id

### API Contract
- **Endpoints**: GET /api/{user_id}/tasks, POST /api/{user_id}/tasks, GET /api/{user_id}/tasks/{id}, PUT /api/{user_id}/tasks/{id}, DELETE /api/{user_id}/tasks/{id}, PATCH /api/{user_id}/tasks/{id}/complete
- **Authentication**: All endpoints require JWT in Authorization header with "Bearer " prefix
- **Authorization**: URL user_id must match JWT user_id for access to be granted

## Enforcement Strategy

### User Isolation Guarantee
- **Mechanism**: Validate that the user_id in the URL path matches the user_id extracted from the JWT token in every endpoint
- **Implementation**: Dependency function that performs this validation and raises 403 Forbidden if they don't match
- **Fallback**: Proper error handling with 403 responses for mismatched user IDs

### Task Ownership Verification
- **Mechanism**: Query tasks with WHERE clause filtering by user_id to ensure only owned tasks are returned
- **Implementation**: All database queries will include user_id filter to prevent unauthorized access
- **Fallback**: Even if user_id validation is bypassed, database-level filtering provides secondary protection

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
