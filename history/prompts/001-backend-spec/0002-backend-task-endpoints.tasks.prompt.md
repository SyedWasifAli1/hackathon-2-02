---
id: {{ID}}
title: {{TITLE}}
stage: {{STAGE}}
date: {{DATE_ISO}}
surface: {{SURFACE}}
model: {{MODEL}}
feature: {{FEATURE}}
branch: {{BRANCH}}
user: {{USER}}
command: {{COMMAND}}
labels: [{{LABELS}}]
links:
  spec: {{LINKS_SPEC}}
  ticket: {{LINKS_TICKET}}
  adr: {{LINKS_ADR}}
  pr: {{LINKS_PR}}
files:
{{FILES_YAML}}
tests:
{{TESTS_YAML}}
---

## Prompt

{{PROMPT_TEXT}}

## Response snapshot

Successfully completed the implementation of tasks T024, T025, and T026 (and also T027):

1. **T024** [Completed]: Implemented POST /api/{user_id}/tasks endpoint in `backend/routes/tasks.py`:
   - Accepts TaskCreateRequest data
   - Uses the create_task service function
   - Returns a properly formatted TaskResponse
   - Includes proper error handling and documentation

2. **T025** [Completed]: Implemented GET /api/{user_id}/tasks/{id} endpoint in `backend/routes/tasks.py`:
   - Retrieves a specific task by ID for a user
   - Uses the get_task_by_id service function
   - Returns 404 error if task not found
   - Returns properly formatted TaskResponse

3. **T026** [Completed]: Implemented PUT /api/{user_id}/tasks/{id} endpoint in `backend/routes/tasks.py`:
   - Accepts TaskUpdateRequest data for partial updates
   - Uses the update_task service function
   - Returns 404 error if task not found
   - Returns properly formatted TaskResponse

4. **T027** [Completed]: Implemented DELETE /api/{user_id}/tasks/{id} endpoint in `backend/routes/tasks.py` (bonus completion):
   - Deletes a specific task by ID for a user
   - Uses the delete_task service function
   - Returns 404 error if task not found
   - Returns success confirmation message

All tasks have been marked as completed in the tasks.md file. The routes file now has complete implementations for all major CRUD operations (Create, Read All, Read One, Update, Delete) for tasks, with proper error handling, type hints, and documentation. The implementation follows the service layer pattern, properly injects database sessions, and returns appropriate response models.

## Outcome

- ✅ Impact: {{OUTCOME_IMPACT}}
- 🧪 Tests: {{TESTS_SUMMARY}}
- 📁 Files: {{FILES_SUMMARY}}
- 🔁 Next prompts: {{NEXT_PROMPTS}}
- 🧠 Reflection: {{REFLECTION_NOTE}}

## Evaluation notes (flywheel)

- Failure modes observed: {{FAILURE_MODES}}
- Graders run and results (PASS/FAIL): {{GRADER_RESULTS}}
- Prompt variant (if applicable): {{PROMPT_VARIANT_ID}}
- Next experiment (smallest change to try): {{NEXT_EXPERIMENT}}
