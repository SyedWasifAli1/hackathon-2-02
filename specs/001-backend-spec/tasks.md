# Tasks: Phase II Todo Backend

## Feature Overview

Implementation of a FastAPI-based backend service for the Phase II Todo application that provides authenticated CRUD operations for user tasks. The backend will verify JWT tokens issued by Better Auth, enforce user data isolation, and persist task data in a Neon PostgreSQL database using SQLModel. The system will follow a stateless architecture with proper authentication-driven access control to ensure each user can only access their own tasks.

## Phase 1: Setup

- [X] T001 Initialize backend project structure using /uv-initialization skill per implementation plan
- [X] T002 [P] Create auth directory: backend/auth/__init__.py
- [X] T003 [P] Create dependencies directory: backend/dependencies/__init__.py
- [X] T004 [P] Create routes directory: backend/routes/__init__.py
- [X] T005 [P] Create utils directory: backend/utils/__init__.py
- [X] T006 [P] Create config directory: backend/config/__init__.py
- [X] T007 [P] Create tests directory: backend/tests/__init__.py
- [X] T008 [P] Create tests/fixtures directory: backend/tests/fixtures/__init__.py
- [X] T009 Initialize project with uv using uv-initialization skill
- [X] T010 Create requirements.txt file with dependencies: FastAPI, SQLModel, asyncpg, PyJWT, python-multipart, pytest, httpx

## Phase 2: Foundational Components

- [X] T011 Create database configuration in backend/db.py with async engine and session
- [X] T012 [P] Create application settings in backend/config/settings.py
- [X] T013 [P] Create main application entry point in backend/main.py
- [X] T014 [P] Create JWT constants in backend/auth/constants.py
- [X] T015 [P] Create JWT handler utilities in backend/auth/jwt_handler.py
- [X] T016 [P] Create authentication dependency functions in backend/dependencies/auth_deps.py
- [X] T017 [P] Create data validation utilities in backend/utils/validators.py

## Phase 3: [US1] Manage Personal Tasks

Goal: As a registered user, I want to create, view, update, and delete my personal tasks so that I can organize my daily activities effectively.

Independent Test: Can be fully tested by creating tasks, viewing them, updating them, and deleting them while ensuring that authentication and authorization are properly enforced.

- [X] T018 [P] [US1] Create Task model in backend/models.py with required fields (id, title, description, completed, user_id, created_at, updated_at)
- [X] T019 [P] [US1] Create Task API response model in backend/models.py
- [X] T020 [P] [US1] Create Task creation request model in backend/models.py
- [X] T021 [P] [US1] Create Task update request model in backend/models.py
- [X] T022 [US1] Create task service functions in backend/services/task_service.py for CRUD operations
- [X] T023 [P] [US1] Implement GET /api/{user_id}/tasks endpoint in backend/routes/tasks.py
- [X] T024 [P] [US1] Implement POST /api/{user_id}/tasks endpoint in backend/routes/tasks.py
- [X] T025 [P] [US1] Implement GET /api/{user_id}/tasks/{id} endpoint in backend/routes/tasks.py
- [X] T026 [P] [US1] Implement PUT /api/{user_id}/tasks/{id} endpoint in backend/routes/tasks.py
- [X] T027 [P] [US1] Implement DELETE /api/{user_id}/tasks/{id} endpoint in backend/routes/tasks.py

## Phase 4: [US2] Toggle Task Completion Status

Goal: As a user, I want to mark my tasks as complete or incomplete so that I can track my progress and prioritize my work.

Independent Test: Can be fully tested by toggling the completion status of tasks and verifying the change is persisted and reflected in subsequent queries.

- [X] T028 [US2] Implement PATCH /api/{user_id}/tasks/{id}/complete endpoint in backend/routes/tasks.py
- [X] T029 [US2] Add toggle completion function to task service in backend/services/task_service.py

## Phase 5: [US3] Secure Task Access

Goal: As a security-conscious user, I want to ensure that I can only access my own tasks and not other users' tasks, so that my personal information remains private.

Independent Test: Can be fully tested by attempting to access tasks with mismatched user IDs and verifying that unauthorized access is prevented.

- [X] T030 [US3] Enhance authentication dependency to validate user_id in JWT matches URL parameter
- [X] T031 [US3] Add user_id validation to all task endpoints to ensure data isolation
- [X] T032 [US3] Add proper error handling for unauthorized access (403 responses)

## Phase 6: Testing

- [X] T033 [P] Create authentication tests in backend/tests/test_auth.py
- [X] T034 [P] Create task-related tests in backend/tests/test_tasks.py
- [X] T035 [P] Create test fixtures in backend/tests/fixtures/ for test data
- [X] T036 Set up test database configuration and cleanup

## Phase 7: Polish & Cross-Cutting Concerns

- [X] T037 Add comprehensive error handling with consistent response format
- [X] T038 Add logging for security events and important operations
- [X] T039 Add input validation for all endpoints
- [X] T040 Add database indexes based on access patterns
- [X] T041 Add proper startup/shutdown event handlers in main.py
- [X] T042 Create Dockerfile for containerized deployment
- [X] T043 Add environment configuration validation
- [X] T044 Update README with setup and usage instructions

## Dependencies

- User Story 1 (Manage Personal Tasks) must be completed before User Story 2 and 3
- Foundational components must be completed before any user stories
- Setup phase must be completed before foundational components

## Parallel Execution Opportunities

- Authentication components can be developed in parallel with database components
- Individual task endpoints can be developed in parallel after models and service layer are established
- Testing can be developed alongside implementation

## Implementation Strategy

- Start with MVP: Basic task CRUD operations with authentication
- Incrementally add security features (user isolation)
- Add advanced features (completion toggling)
- Polish with error handling, logging, and deployment configurations