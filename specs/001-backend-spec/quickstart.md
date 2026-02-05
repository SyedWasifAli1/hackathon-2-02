# Quickstart Guide: Phase II Todo Backend

## Project Setup

### Prerequisites
- Python 3.11+
- pip or uv package manager
- Neon PostgreSQL database instance
- Better Auth configured for JWT generation

### Environment Configuration
1. Create a `.env` file in the backend root directory:
```env
DATABASE_URL=postgresql+asyncpg://username:password@ep-xxxxxx.us-east-1.aws.neon.tech/dbname
BETTER_AUTH_JWT_SECRET=your_jwt_secret_key
UV_INDEX_URL=https://pypi.org/simple/
```

### Installation
1. Navigate to the backend directory:
```bash
cd backend
```

2. Install dependencies using uv:
```bash
uv pip install -r requirements.txt
```

Or using pip:
```bash
pip install -r requirements.txt
```

## Running the Application

### Development Mode
```bash
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Production Mode
```bash
gunicorn main:app -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

## API Usage

### Authentication
All API endpoints require a JWT token in the Authorization header:
```
Authorization: Bearer <jwt_token_here>
```

### Available Endpoints

#### Task Management
- `GET /api/{user_id}/tasks` - Retrieve all tasks for a user
- `POST /api/{user_id}/tasks` - Create a new task
- `GET /api/{user_id}/tasks/{id}` - Retrieve a specific task
- `PUT /api/{user_id}/tasks/{id}` - Update a specific task
- `DELETE /api/{user_id}/tasks/{id}` - Delete a specific task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle task completion status

### Example Requests

#### Create a Task
```bash
curl -X POST http://localhost:8000/api/123/tasks \
  -H "Authorization: Bearer your_jwt_token" \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "description": "Milk, bread, eggs"}'
```

#### Get User's Tasks
```bash
curl -X GET http://localhost:8000/api/123/tasks \
  -H "Authorization: Bearer your_jwt_token"
```

## Testing

### Running Tests
```bash
cd backend
pytest tests/ -v
```

### Test Coverage
```bash
pytest tests/ --cov=src/ --cov-report=html
```

## Configuration

### Settings Location
Application settings are located in `config/settings.py` and can be overridden with environment variables.

### Key Configuration Options
- `DATABASE_URL`: Connection string for Neon PostgreSQL
- `JWT_SECRET_KEY`: Secret key for JWT verification
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time
- `ALGORITHM`: JWT algorithm (typically "HS256")

## Deployment

### Docker
A Dockerfile is provided for containerized deployment:
```bash
docker build -t todo-backend .
docker run -p 8000:8000 todo-backend
```

### Environment Variables for Production
Ensure these variables are set in your production environment:
- `DATABASE_URL`
- `BETTER_AUTH_JWT_SECRET`
- `ENVIRONMENT` (development/production)