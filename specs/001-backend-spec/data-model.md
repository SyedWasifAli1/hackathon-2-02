# Data Model: Phase II Todo Backend

## Entity Definitions

### Task Entity
**Description**: Represents a user's todo item with properties including title, description, completion status, and timestamps.

**Fields**:
- `id` (UUID/Integer): Unique identifier for the task (primary key, auto-generated)
- `title` (String): Required title of the task (max length: 255 characters)
- `description` (String, Optional): Optional detailed description of the task (max length: 1000 characters)
- `completed` (Boolean): Completion status of the task (default: false)
- `user_id` (UUID/Integer): Foreign key linking to the user who owns this task
- `created_at` (DateTime): Timestamp when the task was created (auto-generated)
- `updated_at` (DateTime): Timestamp when the task was last updated (auto-generated, updates on modification)

**Validation Rules**:
- `title` must be between 1 and 255 characters
- `description` (if provided) must be between 1 and 1000 characters
- `completed` must be a boolean value
- `user_id` must reference an existing user
- `created_at` and `updated_at` are automatically managed by the database

**Relationships**:
- Many-to-One: Multiple tasks belong to one user (via `user_id` foreign key)

### User Entity (Referenced)
**Description**: Represents a system user with whom tasks are associated; referenced via user_id foreign key in Task entity.

**Fields** (referenced from Better Auth):
- `id` (UUID/Integer): Unique identifier for the user (primary key)
- Other fields managed by Better Auth system

**Relationships**:
- One-to-Many: One user can have multiple tasks

## State Transitions

### Task Completion State
- `completed: false` → `completed: true`: When user marks task as complete
- `completed: true` → `completed: false`: When user unmarks task as incomplete

## Database Constraints

### Primary Keys
- `Task.id`: Unique identifier for each task

### Foreign Keys
- `Task.user_id` → `User.id`: Ensures referential integrity between tasks and users

### Indexes
- Index on `Task.user_id` for efficient user-specific queries
- Index on `Task.created_at` for chronological sorting
- Composite index on `(user_id, completed)` for filtered queries

## Data Validation

### Input Validation
- Title must be provided and not exceed 255 characters
- Description (if provided) must not exceed 1000 characters
- Completed field must be a valid boolean value
- User_id must correspond to an existing user record

### Business Logic Validation
- Only the task owner (user with matching user_id) can modify the task
- Creation timestamp is set automatically and cannot be overridden
- Update timestamp is updated automatically on any modification