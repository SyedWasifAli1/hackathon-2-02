"""
Configuration for pytest test suite in the Todo Backend.

This module sets up test database configuration and cleanup procedures
to ensure tests run in isolation without affecting the main database.
"""

import pytest
import tempfile
import os
from unittest.mock import patch
from sqlmodel import create_engine
from sqlalchemy.pool import StaticPool
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from contextlib import asynccontextmanager

from main import app
from db import DATABASE_URL, async_engine, AsyncSessionLocal
from models import create_db_and_tables, SQLModel


# Use an in-memory SQLite database for testing to avoid conflicts with main DB
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"


@pytest.fixture(scope="session")
def test_database_url():
    """Provide test database URL."""
    return TEST_DATABASE_URL


@pytest.fixture(scope="session")
def test_engine(test_database_url):
    """Create a test database engine."""
    engine = create_async_engine(
        test_database_url,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )
    yield engine
    # Cleanup after all tests in session are done
    engine.sync_engine.dispose()


@pytest.fixture(scope="function")
async def test_session(test_engine):
    """Create a test database session with transaction rollback."""
    # Create tables in test database
    async with test_engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

    # Create async session
    async_session = sessionmaker(
        test_engine,
        class_=AsyncSession,
        expire_on_commit=False
    )

    async with async_session() as session:
        # Begin a transaction
        async with session.begin() as tx:
            yield session
            # Rollback the transaction to clean up test data
            await tx.rollback()


@pytest.fixture(scope="function")
async def override_db_session(test_session):
    """Override the main app's database session dependency."""
    async def _get_test_db():
        yield test_session

    # Import the get_async_db function from db module
    from db import get_async_db

    # Override the get_async_db dependency
    app.dependency_overrides[get_async_db] = _get_test_db
    yield test_session
    # Remove the override after test
    app.dependency_overrides.pop(get_async_db)


@pytest.fixture
def client(override_db_session):
    """Create a test client with test database dependency override."""
    from fastapi.testclient import TestClient
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture(scope="session", autouse=True)
def setup_test_env():
    """Set up test environment variables."""
    # Store original values
    original_db_url = os.environ.get("DATABASE_URL")

    # Set test database URL
    os.environ["DATABASE_URL"] = TEST_DATABASE_URL

    yield

    # Restore original values
    if original_db_url is not None:
        os.environ["DATABASE_URL"] = original_db_url
    else:
        os.environ.pop("DATABASE_URL", None)


@pytest.fixture
def mock_auth_dependencies():
    """Mock authentication dependencies for testing without JWT validation."""
    from dependencies.auth_deps import get_current_user_id

    async def mock_get_current_user_id():
        return "test_user_123"

    # Override the authentication dependency
    app.dependency_overrides[get_current_user_id] = mock_get_current_user_id
    yield
    # Clean up the override
    app.dependency_overrides.pop(get_current_user_id, None)


# Alternative approach: fixture that temporarily overrides authentication
@pytest.fixture
def client_with_mock_auth(override_db_session):
    """Create a test client with mocked authentication."""
    from fastapi.testclient import TestClient
    from dependencies.auth_deps import get_current_user_id

    async def mock_get_current_user_id():
        return "test_user_123"

    # Temporarily override authentication
    app.dependency_overrides[get_current_user_id] = mock_get_current_user_id

    with TestClient(app) as test_client:
        yield test_client

    # Clean up the override
    app.dependency_overrides.pop(get_current_user_id, None)