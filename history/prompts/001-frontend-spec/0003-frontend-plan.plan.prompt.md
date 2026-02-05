---
id: 0003
title: frontend-plan
stage: plan
date: 2026-01-26
surface: cli
model: claude-sonnet-4-5-20250929
feature: 001-frontend-spec
branch: 001-frontend-spec
user: Claude user
command: /sp.plan
labels: [planning, frontend, architecture, nextjs, authentication]
links:
  spec: ../specs/001-frontend-spec/spec.md
  ticket:
  adr:
  pr:
files:
  - path: specs/001-frontend-spec/plan.md
    action: created
    summary: Created frontend implementation plan with architecture details
  - path: specs/001-frontend-spec/research.md
    action: created
    summary: Created research document with technology decisions
  - path: specs/001-frontend-spec/data-model.md
    action: created
    summary: Created frontend data models
  - path: specs/001-frontend-spec/quickstart.md
    action: created
    summary: Created quickstart guide for frontend development
  - path: specs/001-frontend-spec/contracts/api-contract.md
    action: created
    summary: Created API contract documentation
  - path: CLAUDE.md
    action: updated
    summary: Updated Claude context with frontend technologies
tests:
  - type: constitution-check
    result: passed
    summary: All constitutional requirements verified
  - type: architecture-validation
    result: passed
    summary: Architecture aligns with backend and security requirements
---

## Prompt

You are Claude Code operating in Spec-Kit Plus mode.

Your task is to create the file:
frontend/sp.plan.md

IMPORTANT PRE-READ (MANDATORY):
1. First read and fully understand ALL backend specification files located in:
   - 001-backend-spec/sp.spec.md
   - 001-backend-spec/sp.plan.md
   - 001-backend-spec/sp.tasks.md
   - constitution.md

2. After fully understanding backend behavior, constraints, security rules, and API contracts,
   THEN read frontend specification:
   - frontend/sp.spec.md

Only after reading ALL the above files, create frontend/sp.plan.md.

----------------------------------
GOAL OF THIS FILE
----------------------------------
This file must describe the FRONTEND ARCHITECTURE PLAN for Phase II Todo Web Application.
It must be implementation-ready but contain NO ACTUAL CODE.

----------------------------------
MANDATORY SKILLS TO USE
----------------------------------
You MUST explicitly apply and reference these skills while designing the plan:
- modern-tailwindcss-skills
- building-nextjs-apps

These skills must influence:
- UI structure
- component boundaries
- responsiveness
- modern UX patterns
- scalability decisions

----------------------------------
WHAT TO EXPLAIN IN frontend/sp.plan.md
----------------------------------

1. App Router Structure
   - Overall folder hierarchy under /app
   - Public vs protected routes
   - Layout strategy
   - Route grouping logic
   - Alignment with backend API structure

2. Server vs Client Components Usage
   - Which parts are Server Components and WHY
   - Which parts must be Client Components and WHY
   - How authentication state affects this decision
   - Data fetching boundaries

3. Better Auth Integration Strategy
   - Where Better Auth lives in the app
   - Login / logout lifecycle
   - Session and JWT handling on frontend
   - How JWT is prepared for backend API calls
   - Alignment with constitution.md security rules

4. API Client Architecture
   - Centralized API client design
   - How Authorization headers are injected
   - How backend errors are handled
   - Strict dependency on backend API behavior
   - No business logic leakage into frontend

5. State Management Strategy
   - What state is local vs global
   - Auth state handling
   - Task list state handling
   - Revalidation and refresh strategy
   - Avoiding unnecessary complexity

6. Error & Loading UX
   - Loading states for auth and data
   - Empty states
   - Error states (401, 403, 404, 500)
   - UX behavior aligned with backend responses
   - Use of modern Tailwind UI patterns

----------------------------------
IMPORTANT RULES
----------------------------------
- Do NOT write code
- Do NOT redefine backend logic
- Frontend must fully respect backend as source of truth
- All decisions must align with constitution.md
- This file should clearly guide Claude Code to later implement frontend correctly

----------------------------------
OUTPUT FORMAT
----------------------------------
- Markdown only
- Clear headings
- Clean structure
- Professional architecture language

## Response snapshot

Created comprehensive frontend implementation plan for Todo Web application with:
- Next.js 16+ App Router architecture
- Better Auth integration strategy
- API client architecture with JWT handling
- Server vs Client components usage guidelines
- State management strategy
- Error and loading UX patterns
- Constitution compliance verification
- Complete project structure definition

## Outcome

- ✅ Impact: Created complete frontend architecture plan aligned with backend and security requirements
- 🧪 Tests: Constitution check and architecture validation passed
- 📁 Files: Created plan, research, data-model, quickstart, and contracts documentation
- 🔁 Next prompts: Ready for /sp.tasks to generate implementation tasks
- 🧠 Reflection: Plan thoroughly considers backend integration and security requirements

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
