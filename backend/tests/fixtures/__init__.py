"""
Test fixtures for the Todo Backend test suite.

This module provides reusable test fixtures for common testing scenarios,
including user data, task data, authentication tokens, and database mocks.
"""

import pytest
from datetime import datetime, timedelta
import jwt
from unittest.mock import Mock, AsyncMock
from config.settings import settings


@pytest.fixture
def sample_user():
    """Provide sample user data for testing."""
    return {
        "id": "test_user_123",
        "email": "test@example.com",
        "name": "Test User",
        "created_at": datetime.utcnow().isoformat(),
        "updated_at": datetime.utcnow().isoformat()
    }


@pytest.fixture
def sample_task():
    """Provide sample task data for testing."""
    return {
        "id": 1,
        "title": "Test Task",
        "description": "This is a test task",
        "completed": False,
        "user_id": "test_user_123",
        "created_at": datetime.utcnow().isoformat(),
        "updated_at": datetime.utcnow().isoformat()
    }


@pytest.fixture
def sample_tasks_list():
    """Provide a list of sample tasks for testing."""
    return [
        {
            "id": 1,
            "title": "First Task",
            "description": "Description for first task",
            "completed": False,
            "user_id": "test_user_123",
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat()
        },
        {
            "id": 2,
            "title": "Second Task",
            "description": "Description for second task",
            "completed": True,
            "user_id": "test_user_123",
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat()
        }
    ]


@pytest.fixture
def valid_jwt_token(sample_user):
    """Generate a valid JWT token for testing."""
    payload = {
        "sub": sample_user["id"],
        "email": sample_user["email"],
        "name": sample_user["name"],
        "exp": datetime.utcnow() + timedelta(hours=1),
        "iat": datetime.utcnow()
    }

    token = jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.ALGORITHM
    )
    return token


@pytest.fixture
def expired_jwt_token(sample_user):
    """Generate an expired JWT token for testing."""
    payload = {
        "sub": sample_user["id"],
        "email": sample_user["email"],
        "name": sample_user["name"],
        "exp": datetime.utcnow() - timedelta(minutes=1),  # Already expired
        "iat": datetime.utcnow() - timedelta(hours=1)
    }

    token = jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.ALGORITHM
    )
    return token


@pytest.fixture
def invalid_jwt_token():
    """Return an invalid JWT token for testing."""
    return "invalid.token.string.for.testing"


@pytest.fixture
def mock_db_session():
    """Mock database session for testing."""
    session = Mock()

    # Mock common session methods
    session.add = Mock()
    session.commit = Mock()
    session.refresh = Mock()
    session.rollback = Mock()
    session.close = Mock()
    session.execute = Mock()

    return session


@pytest.fixture
def mock_task_service():
    """Mock task service for testing."""
    service = Mock()

    # Mock service methods
    service.create_task = Mock()
    service.get_task = Mock()
    service.get_tasks = Mock()
    service.update_task = Mock()
    service.delete_task = Mock()
    service.toggle_task_completion = Mock()

    return service


@pytest.fixture
def mock_auth_dependency():
    """Mock authentication dependency for testing."""
    # Create a mock async function that returns user data
    async def mock_verify_token(token: str):
        return {"sub": "test_user_123", "email": "test@example.com"}

    return mock_verify_token


@pytest.fixture
def mock_user_id_dependency():
    """Mock user ID validation dependency for testing."""
    async def mock_verify_user_id_match(token_data: dict, url_user_id: str):
        # Return True if user IDs match
        return token_data.get("sub") == url_user_id

    return mock_verify_user_id_match


@pytest.fixture
def api_client_headers(valid_jwt_token):
    """Provide common API client headers with authentication."""
    return {
        "Authorization": f"Bearer {valid_jwt_token}",
        "Content-Type": "application/json"
    }


@pytest.fixture
def invalid_api_client_headers():
    """Provide API client headers with invalid authentication."""
    return {
        "Authorization": "Bearer invalid.token.here",
        "Content-Type": "application/json"
    }


@pytest.fixture
def sample_task_creation_request():
    """Provide sample request data for task creation."""
    return {
        "title": "New Task",
        "description": "Description of the new task",
        "completed": False
    }


@pytest.fixture
def sample_task_update_request():
    """Provide sample request data for task updates."""
    return {
        "title": "Updated Task Title",
        "description": "Updated task description",
        "completed": True
    }


@pytest.fixture
def mock_settings():
    """Mock application settings for testing."""
    settings_mock = Mock()
    settings_mock.DATABASE_URL = "sqlite:///./test.db"
    settings_mock.JWT_SECRET_KEY = "test-secret-key-for-testing"
    settings_mock.ALGORITHM = "HS256"
    settings_mock.ACCESS_TOKEN_EXPIRE_MINUTES = 30
    settings_mock.TESTING = True
    return settings_mock


@pytest.fixture
def test_database_url():
    """Provide a test database URL."""
    return "sqlite:///./test.db"


@pytest.fixture
def mock_datetime_now():
    """Mock datetime.now() for consistent testing."""
    fixed_time = datetime(2023, 1, 1, 12, 0, 0)

    class MockDatetime:
        @classmethod
        def now(cls):
            return fixed_time

        @classmethod
        def utcnow(cls):
            return fixed_time

    return MockDatetime


# Parametrized fixtures for testing multiple scenarios

@pytest.fixture(params=[
    {"title": "Short", "description": "Valid task"},
    {"title": "A" * 255, "description": "Task with maximum length title"},
    {"title": "Normal Task", "description": "A" * 1000},  # Maximum description length
])
def various_task_data(request):
    """Parametrized fixture for testing various task data combinations."""
    return request.param


@pytest.fixture(params=[
    ("test_user_123", "test_user_123", True),  # Matching IDs
    ("test_user_123", "different_user_456", False),  # Non-matching IDs
    ("", "test_user_123", False),  # Empty token ID
    ("test_user_123", "", False),  # Empty URL ID
])
def user_id_pairs(request):
    """Parametrized fixture for testing user ID matching scenarios."""
    return request.param


@pytest.fixture(params=[
    {"completed": True},
    {"completed": False},
    {"title": "Updated Title", "completed": True},
    {"description": "Updated description", "completed": False},
])
def various_task_updates(request):
    """Parametrized fixture for testing various task update scenarios."""
    return request.param


# Async mock fixtures

@pytest.fixture
def async_mock():
    """Provide an async mock object."""
    return AsyncMock


@pytest.fixture
def mock_async_session():
    """Mock async database session for testing."""
    session = AsyncMock()

    # Mock async session methods
    session.add = AsyncMock()
    session.commit = AsyncMock()
    session.refresh = AsyncMock()
    session.rollback = AsyncMock()
    session.close = AsyncMock()
    session.execute = AsyncMock()

    return session


@pytest.fixture
def mock_async_task_service():
    """Mock async task service for testing."""
    service = AsyncMock()

    # Mock async service methods
    service.create_task = AsyncMock()
    service.get_task = AsyncMock()
    service.get_tasks = AsyncMock()
    service.update_task = AsyncMock()
    service.delete_task = AsyncMock()
    service.toggle_task_completion = AsyncMock()

    return service