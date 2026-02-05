# Todo Backend

FastAPI-based backend service for the Phase II Todo application that provides authenticated CRUD operations for user tasks. The backend verifies JWT tokens issued by Better Auth, enforces user data isolation, and persists task data in a Neon PostgreSQL database using SQLModel.

## Setup

### Prerequisites
- Python 3.11+
- uv package manager

### Installation Steps

1. Clone the repository and navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Install dependencies using uv:
   ```bash
   uv sync
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. Run the application:
   ```bash
   uv run uvicorn main:app --reload
   ```

## Environment Configuration

The application supports the following environment variables that should be configured in your `.env` file:

| Variable | Description | Default Value | Required |
|----------|-------------|---------------|----------|
| `ENVIRONMENT` | Application environment (development/staging/production) | `development` | No |
| `DEBUG` | Enable debug mode | `False` | No |
| `DATABASE_URL` | PostgreSQL database connection string | `postgresql+asyncpg://user:password@localhost/todo_db` | Yes |
| `BETTER_AUTH_JWT_SECRET` | JWT secret key (at least 32 characters) | `your-default-secret-key-change-in-production` | Yes |
| `ALGORITHM` | JWT algorithm | `HS256` | No |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | JWT token expiration time in minutes | `30` | No |
| `ALLOWED_ORIGINS` | Allowed origins for CORS | `*` | No |
| `NEON_POOL_SIZE` | Connection pool size | `10` | No |
| `NEON_MAX_OVERFLOW` | Maximum connection overflow | `20` | No |

### Environment Validation

The application validates configuration settings on startup:
- Environment must be one of: development, staging, production
- JWT secret key must be at least 32 characters long
- Access token expiration must be between 1 and 10080 minutes (1 week)
- Pool sizes must be between 1 and 100
- Database URL must use postgresql+asyncpg scheme
- JWT algorithm must be HS256, HS512, or RS256

## API Endpoints

The API provides the following endpoints for managing tasks:

### Task Management

- `GET /api/{user_id}/tasks` - Get all tasks for a user
- `POST /api/{user_id}/tasks` - Create a new task
- `GET /api/{user_id}/tasks/{task_id}` - Get a specific task
- `PUT /api/{user_id}/tasks/{task_id}` - Update a specific task
- `DELETE /api/{user_id}/tasks/{task_id}` - Delete a specific task
- `PATCH /api/{user_id}/tasks/{task_id}/complete` - Toggle task completion status

### Authentication

All endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer <jwt_token>
```

## Running Tests

Execute the test suite using pytest:
```bash
uv run pytest
```

For detailed test output:
```bash
uv run pytest -v
```

## Development

### Running in Development Mode
```bash
uv run uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Running with Specific Environment
```bash
ENVIRONMENT=development DEBUG=True uv run uvicorn main:app --reload
```

## Dependencies

- Python 3.11+
- FastAPI
- SQLModel
- asyncpg
- PyJWT
- python-multipart
- pytest
- httpx
- uvicorn
- python-dotenv
- pydantic-settings

## Project Structure

```
backend/
├── main.py                 # FastAPI application entry point with startup/shutdown handlers
├── db.py                   # Database connection and session management
├── models.py               # SQLModel definitions (Task, User)
├── auth/
│   ├── __init__.py
│   ├── jwt_handler.py      # JWT verification utilities
│   └── constants.py        # Auth-related constants
├── dependencies/
│   ├── __init__.py
│   └── auth_deps.py        # Authentication dependency functions
├── routes/
│   ├── __init__.py
│   └── tasks.py            # Task-related route handlers with comprehensive error handling
├── utils/
│   ├── __init__.py
│   ├── validators.py       # Data validation utilities
│   └── error_handlers.py   # Standardized error responses and logging
├── config/
│   ├── __init__.py
│   └── settings.py         # Application settings and configuration with validation
├── services/
│   └── task_service.py     # Business logic for task operations
└── tests/
    ├── conftest.py         # Test configuration with database setup and cleanup
    ├── test_auth.py        # Authentication functionality tests
    ├── test_tasks.py       # Task-related functionality tests
    └── fixtures/           # Test data fixtures
```

## Docker Support

The application includes Docker support for containerized deployment:

Build the Docker image:
```bash
docker build -t todo-backend .
```

Run with Docker:
```bash
docker run -p 8000:8000 -e DATABASE_URL=... -e BETTER_AUTH_JWT_SECRET=... todo-backend
```

## Security Features

- JWT token-based authentication
- User data isolation (users can only access their own tasks)
- Input validation and sanitization
- Comprehensive error handling
- Security event logging
- Environment configuration validation