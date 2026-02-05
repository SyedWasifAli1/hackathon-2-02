# API Contracts: Todo Web Frontend

## Authentication Endpoints

### POST /api/auth/login
**Description**: Authenticate user and return JWT token
**Request**:
- Headers: Content-Type: application/json
- Body: { "email": "string", "password": "string" }

**Response**:
- 200: { "token": "jwt_token_string", "user_id": "user_id_string", "expires_in": "seconds" }
- 401: { "error": "Invalid credentials" }

### POST /api/auth/register
**Description**: Register new user account
**Request**:
- Headers: Content-Type: application/json
- Body: { "email": "string", "password": "string", "name": "string" }

**Response**:
- 201: { "token": "jwt_token_string", "user_id": "user_id_string", "expires_in": "seconds" }
- 400: { "error": "Validation error" }
- 409: { "error": "User already exists" }

## Task Management Endpoints

### GET /api/{user_id}/tasks
**Description**: Retrieve all tasks for authenticated user
**Headers**: Authorization: Bearer {jwt_token}
**Response**:
- 200: { "tasks": [TaskObject], "total": number }
- 401: { "error": "Unauthorized" }
- 403: { "error": "Forbidden" }

### POST /api/{user_id}/tasks
**Description**: Create new task for user
**Headers**: Authorization: Bearer {jwt_token}
**Request Body**: { "title": "string", "description": "string", "completed": "boolean" }
**Response**:
- 201: { "id": "task_id", "title": "string", "description": "string", "completed": "boolean", "user_id": "user_id", "created_at": "timestamp", "updated_at": "timestamp" }
- 400: { "error": "Validation error" }
- 401: { "error": "Unauthorized" }
- 403: { "error": "Forbidden" }

### GET /api/{user_id}/tasks/{id}
**Description**: Get specific task by ID
**Headers**: Authorization: Bearer {jwt_token}
**Response**:
- 200: TaskObject
- 401: { "error": "Unauthorized" }
- 403: { "error": "Forbidden" }
- 404: { "error": "Task not found" }

### PUT /api/{user_id}/tasks/{id}
**Description**: Update existing task
**Headers**: Authorization: Bearer {jwt_token}
**Request Body**: { "title": "string", "description": "string", "completed": "boolean" }
**Response**:
- 200: Updated TaskObject
- 400: { "error": "Validation error" }
- 401: { "error": "Unauthorized" }
- 403: { "error": "Forbidden" }
- 404: { "error": "Task not found" }

### DELETE /api/{user_id}/tasks/{id}
**Description**: Delete specific task
**Headers**: Authorization: Bearer {jwt_token}
**Response**:
- 204: No content
- 401: { "error": "Unauthorized" }
- 403: { "error": "Forbidden" }
- 404: { "error": "Task not found" }

### PATCH /api/{user_id}/tasks/{id}/complete
**Description**: Toggle completion status of task
**Headers**: Authorization: Bearer {jwt_token}
**Request Body**: { "completed": "boolean" }
**Response**:
- 200: Updated TaskObject
- 400: { "error": "Validation error" }
- 401: { "error": "Unauthorized" }
- 403: { "error": "Forbidden" }
- 404: { "error": "Task not found" }

## Task Object Structure

```
{
  "id": "string",
  "title": "string",
  "description": "string | null",
  "completed": "boolean",
  "user_id": "string",
  "created_at": "ISO date string",
  "updated_at": "ISO date string"
}
```