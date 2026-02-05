---
id: spec-1
title: Create Phase II Todo Backend Spec
stage: spec
date: 2026-01-26
tags: [spec, backend, todo-app, jwt, auth]
---

# Create Phase II Todo Backend Spec

## Prompt

You are Claude Code working in Spec-Kit Plus mode.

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

This file must describe WHAT the backend must do, not HOW.

## Response

Created a comprehensive backend specification for the Phase II Todo Backend that defines all required functional requirements, backend scope, authentication requirements, data model requirements, and non-functional requirements. The specification follows the template structure and describes WHAT the backend must do without specifying HOW to implement it. The spec includes user scenarios, functional requirements (31 total), backend scope with responsibilities and limitations, authentication requirements, data model requirements, and non-functional requirements. All requirements are testable and measurable outcomes are defined.