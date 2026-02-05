# Data Models: Todo Web Frontend

## TypeScript Type Definitions

## Task Entity

### Properties
- **id**: string | unique identifier for the task
- **title**: string | required title of the task
- **description**: string | optional description of the task (nullable)
- **completed**: boolean | completion status of the task (default: false)
- **user_id**: string | foreign key linking to the user who owns the task
- **created_at**: Date | timestamp when the task was created
- **updated_at**: Date | timestamp when the task was last updated

### Validation Rules
- Title must be between 1 and 255 characters
- Description can be empty but limited to 1000 characters if provided
- Completed must be a boolean value
- Required fields: id, title, user_id

### TypeScript Interface
```typescript
interface Task {
  id: string;
  title: string;
  description?: string | null;
  completed: boolean;
  user_id: string;
  created_at: Date;
  updated_at: Date;
}
```

## User Session Entity

### Properties
- **user_id**: string | unique identifier for the authenticated user
- **jwt_token**: string | JWT token for API authentication
- **expires_at**: Date | expiration time of the JWT token
- **authenticated**: boolean | current authentication status

### Validation Rules
- JWT token must be present when authenticated is true
- Expires_at must be in the future when authenticated
- User_id must match the token's embedded user_id

### TypeScript Interface
```typescript
interface UserSession {
  user_id: string;
  jwt_token: string;
  expires_at: Date;
  authenticated: boolean;
}
```

## API Response Structures

### Task List Response
- **tasks**: Array<Task> | list of task objects
- **total**: number | total count of tasks
- **page**: number | current page number (for pagination)

### TypeScript Interface
```typescript
interface TaskListResponse {
  tasks: Task[];
  total: number;
  page: number;
}
```

### Error Response
- **error**: string | error message
- **code**: number | HTTP status code
- **details**: object | additional error details (optional)

### TypeScript Interface
```typescript
interface ErrorResponse {
  error: string;
  code: number;
  details?: object;
}
```