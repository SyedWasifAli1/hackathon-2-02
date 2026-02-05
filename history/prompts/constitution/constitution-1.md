---
id: constitution-1
title: Create Todo App Constitution
stage: constitution
date: 2026-01-26
tags: [constitution, todo-app, security, auth]
---

# Create Todo App Constitution

## Prompt

You are an expert system architect.

Create a file named /constitution.md for a Phase II Todo Full-Stack Web Application.

Context:
- Console todo app is already completed (Phase I)
- Now converting it into a multi-user web app
- Backend: FastAPI + SQLModel + Neon PostgreSQL
- Frontend: Next.js 16 App Router
- Authentication: Better Auth (JWT based)
- Spec-Driven Development using Spec-Kit Plus
- No manual coding is allowed

In this constitution.md, clearly define:

1. Business Rules
   - Task ownership rules
   - User isolation
   - Who can create, read, update, delete tasks
   - Completion toggle behavior

2. Authentication & Authorization Logic
   - How Better Auth issues JWT
   - How JWT is sent to backend
   - How backend verifies JWT
   - How user_id in URL must match JWT user_id
   - What happens on auth failure

3. API Security Rules
   - Mandatory Authorization header
   - Token expiry handling
   - 401 vs 403 behavior
   - No cross-user data access allowed

4. Data Consistency Rules
   - Task always

## Response

Created a comprehensive constitution.md file that defines the core principles for the Todo App Phase II project, including multi-user data isolation, authentication-driven access control, task ownership rules, secure API communication, and data consistency requirements. The constitution also covers security requirements for authentication & authorization logic and API security rules as requested by the user.