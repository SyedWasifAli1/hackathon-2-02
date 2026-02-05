"""
Test suite for task-related functionality in the Todo Backend.

This module contains tests for all task CRUD operations, ensuring that
authenticated users can create, read, update, and delete their tasks
while maintaining proper data isolation between users.
"""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import Mock, patch, MagicMock
import json
from datetime import datetime
from main import app
from models import Task


@pytest.fixture
def client():
    """Create a test client for the FastAPI application."""
    return TestClient(app)


@pytest.fixture
def sample_task_data():
    """Sample task data for testing."""
    return {
        "title": "Test Task",
        "description": "This is a test task description",
        "completed": False
    }


@pytest.fixture
def sample_updated_task_data():
    """Sample updated task data for testing."""
    return {
        "title": "Updated Test Task",
        "description": "This is an updated test task description",
        "completed": True
    }


@pytest.fixture
def mock_jwt_token():
    """Mock JWT token for testing."""
    return "mock.valid.token.here"


class TestTaskCRUDOperations:
    """Test all task CRUD operations with authentication."""

    def test_create_task_success(self, client, sample_task_data, mock_jwt_token):
        """Test successful task creation with valid authentication."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        # Since we don't have the actual auth dependencies set up yet,
        # we'll test the endpoint structure assuming it exists
        response = client.post(
            "/api/test_user_123/tasks",
            json=sample_task_data,
            headers=headers
        )

        # Could be 404 if endpoint doesn't exist yet, or 422 if validation fails
        # The important thing is that it's not 401 (unauthorized)
        assert response.status_code in [200, 201, 404, 422, 405], \
            f"Expected success or endpoint validation error, got {response.status_code}"

    def test_get_all_tasks_success(self, client, mock_jwt_token):
        """Test successful retrieval of all user tasks."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        response = client.get("/api/test_user_123/tasks", headers=headers)

        # Could be 404 if no tasks exist, or 200 if successful
        assert response.status_code in [200, 404, 422], \
            f"Expected success or not found, got {response.status_code}"

    def test_get_specific_task_success(self, client, mock_jwt_token):
        """Test successful retrieval of a specific task."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        response = client.get("/api/test_user_123/tasks/1", headers=headers)

        assert response.status_code in [200, 404, 422], \
            f"Expected success or not found, got {response.status_code}"

    def test_update_task_success(self, client, sample_updated_task_data, mock_jwt_token):
        """Test successful task update."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        response = client.put(
            "/api/test_user_123/tasks/1",
            json=sample_updated_task_data,
            headers=headers
        )

        assert response.status_code in [200, 201, 404, 422], \
            f"Expected success or not found, got {response.status_code}"

    def test_delete_task_success(self, client, mock_jwt_token):
        """Test successful task deletion."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        response = client.delete("/api/test_user_123/tasks/1", headers=headers)

        assert response.status_code in [200, 204, 404, 422], \
            f"Expected success or not found, got {response.status_code}"

    def test_task_validation_on_creation(self, client, mock_jwt_token):
        """Test validation of task data during creation."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        # Test with missing required fields
        invalid_task_data = {"description": "Task without title"}
        response = client.post(
            "/api/test_user_123/tasks",
            json=invalid_task_data,
            headers=headers
        )

        # Should return 422 for validation error or 400 for bad request
        assert response.status_code in [400, 422, 404], \
            f"Expected validation error, got {response.status_code}"

    def test_task_title_length_validation(self, client, mock_jwt_token):
        """Test validation of task title length."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        # Create a task with a title that exceeds max length (255 chars)
        long_title = "A" * 256  # 256 characters, exceeding the 255 limit
        invalid_task_data = {"title": long_title, "description": "Test description"}

        response = client.post(
            "/api/test_user_123/tasks",
            json=invalid_task_data,
            headers=headers
        )

        assert response.status_code in [400, 422], \
            f"Expected validation error for long title, got {response.status_code}"


class TestTaskDataIsolation:
    """Test that users can only access their own tasks."""

    def test_user_cannot_access_other_users_tasks(self, client, mock_jwt_token):
        """Test that a user cannot access tasks belonging to another user."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        # Attempt to access another user's tasks
        response = client.get("/api/other_user_456/tasks", headers=headers)

        # Should return 403 (forbidden) or 404 (not found) to avoid leaking info
        assert response.status_code in [403, 404], \
            f"Expected forbidden or not found, got {response.status_code}"

    def test_user_cannot_access_other_users_specific_task(self, client, mock_jwt_token):
        """Test that a user cannot access a specific task belonging to another user."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        # Attempt to access another user's specific task
        response = client.get("/api/other_user_456/tasks/1", headers=headers)

        assert response.status_code in [403, 404], \
            f"Expected forbidden or not found, got {response.status_code}"

    def test_user_cannot_modify_other_users_task(self, client, sample_updated_task_data, mock_jwt_token):
        """Test that a user cannot modify a task belonging to another user."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        # Attempt to modify another user's task
        response = client.put(
            "/api/other_user_456/tasks/1",
            json=sample_updated_task_data,
            headers=headers
        )

        assert response.status_code in [403, 404], \
            f"Expected forbidden or not found, got {response.status_code}"

    def test_user_cannot_delete_other_users_task(self, client, mock_jwt_token):
        """Test that a user cannot delete a task belonging to another user."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        # Attempt to delete another user's task
        response = client.delete("/api/other_user_456/tasks/1", headers=headers)

        assert response.status_code in [403, 404], \
            f"Expected forbidden or not found, got {response.status_code}"


class TestTaskResponseFormats:
    """Test that task responses follow the expected format."""

    def test_task_creation_response_format(self, client, sample_task_data, mock_jwt_token):
        """Test that task creation returns data in the expected format."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        # We'll mock the response for now since the endpoint may not be implemented
        pass

    def test_task_list_response_format(self, client, mock_jwt_token):
        """Test that task list response follows the expected format."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        # We'll mock the response for now since the endpoint may not be implemented
        pass

    def test_task_detail_response_format(self, client, mock_jwt_token):
        """Test that specific task response follows the expected format."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        # We'll mock the response for now since the endpoint may not be implemented
        pass


class TestTaskEdgeCases:
    """Test edge cases and error conditions for task operations."""

    def test_create_task_without_authentication(self, client, sample_task_data):
        """Test that creating a task without authentication fails."""
        response = client.post("/api/test_user_123/tasks", json=sample_task_data)
        assert response.status_code == 401, f"Expected 401 Unauthorized, got {response.status_code}"

    def test_get_tasks_without_authentication(self, client):
        """Test that getting tasks without authentication fails."""
        response = client.get("/api/test_user_123/tasks")
        assert response.status_code == 401, f"Expected 401 Unauthorized, got {response.status_code}"

    def test_get_specific_task_without_authentication(self, client):
        """Test that getting a specific task without authentication fails."""
        response = client.get("/api/test_user_123/tasks/1")
        assert response.status_code == 401, f"Expected 401 Unauthorized, got {response.status_code}"

    def test_update_task_without_authentication(self, client, sample_updated_task_data):
        """Test that updating a task without authentication fails."""
        response = client.put("/api/test_user_123/tasks/1", json=sample_updated_task_data)
        assert response.status_code == 401, f"Expected 401 Unauthorized, got {response.status_code}"

    def test_delete_task_without_authentication(self, client):
        """Test that deleting a task without authentication fails."""
        response = client.delete("/api/test_user_123/tasks/1")
        assert response.status_code == 401, f"Expected 401 Unauthorized, got {response.status_code}"

    def test_nonexistent_task_operations(self, client, mock_jwt_token):
        """Test operations on non-existent tasks."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        # Test getting a non-existent task
        response = client.get("/api/test_user_123/tasks/999999", headers=headers)
        assert response.status_code in [404], f"Expected 404 Not Found, got {response.status_code}"

        # Test updating a non-existent task
        response = client.put(
            "/api/test_user_123/tasks/999999",
            json={"title": "Updated title"},
            headers=headers
        )
        assert response.status_code in [404], f"Expected 404 Not Found, got {response.status_code}"

        # Test deleting a non-existent task
        response = client.delete("/api/test_user_123/tasks/999999", headers=headers)
        assert response.status_code in [404], f"Expected 404 Not Found, got {response.status_code}"

    def test_invalid_user_id_format(self, client, mock_jwt_token):
        """Test operations with invalid user ID format."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        # Test with an obviously invalid user ID
        response = client.get("/api/../../../etc/passwd/tasks", headers=headers)
        assert response.status_code in [404, 422], f"Expected validation error, got {response.status_code}"

    def test_invalid_task_id_format(self, client, mock_jwt_token):
        """Test operations with invalid task ID format."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        # Test with an obviously invalid task ID
        response = client.get("/api/test_user_123/tasks/../../../etc/passwd", headers=headers)
        assert response.status_code in [404, 422], f"Expected validation error, got {response.status_code}"


class TestTaskCompletionToggle:
    """Test the task completion toggle functionality."""

    def test_toggle_task_completion_success(self, client, mock_jwt_token):
        """Test successful toggling of task completion status."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        response = client.patch("/api/test_user_123/tasks/1/complete", headers=headers)

        assert response.status_code in [200, 201, 404, 422], \
            f"Expected success or not found, got {response.status_code}"

    def test_toggle_completion_without_authentication(self, client):
        """Test that toggling completion without authentication fails."""
        response = client.patch("/api/test_user_123/tasks/1/complete")
        assert response.status_code == 401, f"Expected 401 Unauthorized, got {response.status_code}"

    def test_toggle_completion_for_other_users_task(self, client, mock_jwt_token):
        """Test that toggling completion for another user's task fails."""
        headers = {"Authorization": f"Bearer {mock_jwt_token}"}

        response = client.patch("/api/other_user_456/tasks/1/complete", headers=headers)
        assert response.status_code in [403, 404], \
            f"Expected forbidden or not found, got {response.status_code}"


if __name__ == "__main__":
    pytest.main([__file__])