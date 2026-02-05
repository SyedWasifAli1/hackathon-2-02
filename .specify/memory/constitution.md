<!-- SYNC IMPACT REPORT
Version change: N/A -> 1.0.0
Modified principles: N/A (new constitution)
Added sections: All sections
Removed sections: N/A
Templates requiring updates:
- ✅ .specify/templates/plan-template.md
- ✅ .specify/templates/spec-template.md
- ✅ .specify/templates/tasks-template.md
- ✅ .specify/templates/commands/*.md
Follow-up TODOs: None
-->
# Todo App Constitution

## Core Principles

### I. Multi-User Data Isolation
Each user's data is completely isolated from other users. Tasks, user profiles, and associated data must only be accessible by the owning user. Cross-user data access is strictly prohibited without explicit authorization mechanisms. This ensures privacy and security in the multi-user environment.

### II. Authentication-Driven Access Control
All API endpoints require valid authentication tokens. Better Auth JWTs must be validated on every authenticated request. User identity from JWT must match the resource owner for any CRUD operations. Unauthorized access attempts must result in appropriate HTTP error codes (401/403).

### III. Task Ownership and Lifecycle Management
Tasks belong exclusively to their creator. Users can only create, read, update, and delete their own tasks. Task completion toggling follows the same ownership rules. When a user deletes their account, their tasks must be handled according to the retention policy. This ensures data integrity and proper user control.

### IV. Secure API Communication
All backend communication must use secure authentication headers. JWT tokens must be properly validated with appropriate expiry handling. API endpoints must enforce proper authorization checks before processing requests. Error responses must not leak sensitive information about the system or other users.

### V. Data Consistency and Integrity
Task entities must maintain referential integrity with user accounts. All database operations must be atomic and consistent. Foreign key relationships between users and tasks must be enforced. Data validation must occur at both frontend and backend layers to prevent corruption.

### VI. Audit Trail and Compliance
All user actions that modify data must be logged for audit purposes. Authentication failures and security events must be monitored. User consent for data processing must be obtained and maintained. Compliance with data protection regulations must be ensured.

## Security Requirements

### Authentication & Authorization Logic
- Better Auth issues JWT tokens upon successful login
- JWT tokens are sent to backend via Authorization: Bearer header
- Backend verifies JWT signature and validity before processing requests
- User_id in URL path must match the user_id in the JWT payload
- Authentication failures result in 401 Unauthorized responses
- Authorization failures result in 403 Forbidden responses

### API Security Rules
- All authenticated endpoints require mandatory Authorization header
- JWT token expiry must be handled gracefully with refresh mechanisms
- 401 Unauthorized for invalid/expired tokens
- 403 Forbidden for valid tokens without sufficient permissions
- No cross-user data access is allowed without explicit sharing mechanisms
- Rate limiting must be implemented to prevent abuse

## Development Workflow

### Implementation Guidelines
- No manual coding is allowed; all development must follow Spec-Driven Development using Spec-Kit Plus
- Specifications must be created/updated before implementation begins
- Backend: FastAPI + SQLModel + Neon PostgreSQL
- Frontend: Next.js 16 App Router with Better Auth integration
- All changes must pass through proper review and testing processes

### Quality Gates
- All API endpoints must have proper authentication and authorization
- Database migrations must be version-controlled and tested
- Frontend must properly handle authentication state
- Error handling must be consistent across the application
- Security scanning must pass before deployment

## Governance

This constitution governs all development activities for the Todo App Phase II project. All team members must comply with these principles. Any deviation requires documented justification and approval. Changes to this constitution require formal amendment procedures with proper review and approval processes.

Amendments must include:
- Justification for the change
- Impact assessment on existing codebase
- Migration plan if applicable
- Approval from project stakeholders

**Version**: 1.0.0 | **Ratified**: 2026-01-26 | **Last Amended**: 2026-01-26