# Todo App - Hackathon II

## Project Overview
This is a monorepo using GitHub Spec-Kit for spec-driven development.

## Spec-Kit Structure
Specifications are organized in /specs:
- /specs/overview.md - Project overview
- /specs/features/ - Feature specs (what to build)
- /specs/api/ - API endpoint and MCP tool specs
- /specs/database/ - Schema and model specs
- /specs/ui/ - Component and page specs

## How to Use Specs
1. Always read relevant spec before implementing
2. Reference specs with: @specs/features/task-crud.md
3. Update specs if requirements change

## Project Structure
- /frontend - Next.js 16 app
- /backend - Python FastAPI server

## Development Workflow
1. Read spec: @specs/features/[feature].md
2. Implement backend: @backend/CLAUDE.md
3. Implement frontend: @frontend/CLAUDE.md
4. Test and iterate

## Commands
- Frontend: cd frontend && npm run dev
- Backend: cd backend && uvicorn main:app --reload
- Both: docker-compose up

## Active Technologies
- Python 3.11 + FastAPI, SQLModel, Neon PostgreSQL driver, PyJWT, python-multipart (001-backend-spec)
- Neon PostgreSQL database accessed via SQLModel ORM (001-backend-spec)
- JavaScript/TypeScript with Next.js 16+ App Router + Next.js 16+, React 19+, Better Auth, Tailwind CSS, React Hook Form, Zod for validation (001-frontend-spec)
- Browser localStorage/sessionStorage for JWT token persistence, React state management (001-frontend-spec)
- JavaScript/TypeScript with Next.js 16+ App Router, React 19+ + Next.js 16+, Better Auth, Tailwind CSS, React Hook Form, Zod for validation (001-frontend-spec)

## Recent Changes
- 001-backend-spec: Added Python 3.11 + FastAPI, SQLModel, Neon PostgreSQL driver, PyJWT, python-multipart
