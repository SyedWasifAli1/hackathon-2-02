"""
Task routes module for the Todo Backend application.

This module defines all task-related API endpoints.
"""

from fastapi import APIRouter, Depends, HTTPException, Request
from sqlmodel import Session
from typing import List
from pydantic import ValidationError
import logging

from db import get_session
from models import TaskResponse, TaskCreateRequest, TaskUpdateRequest
from services.task_service import get_user_tasks, create_task, get_task_by_id, update_task, delete_task, toggle_task_completion
from dependencies.auth_deps import get_current_user_id
from utils.error_handlers import (
    CustomHTTPException,
    ErrorCode,
    log_security_event,
    log_operation
)

router = APIRouter(prefix="/{user_id}/tasks", tags=["tasks"])


@router.get("/", response_model=List[TaskResponse])
async def get_tasks(
    request: Request,
    authenticated_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Get all tasks for a user.

    Args:
        request: FastAPI request object for logging
        authenticated_user_id (str): The authenticated user ID verified by auth dependency
        session: Database session dependency

    Returns:
        List of tasks for the user
    """
    try:
        # The auth dependency ensures that authenticated_user_id matches the URL user_id
        user_id = int(authenticated_user_id)

        # Log the operation
        log_operation(
            "GET_USER_TASKS",
            user_id=authenticated_user_id,
            details={
                "path": str(request.url),
                "method": request.method,
                "user_id": user_id
            }
        )

        tasks = get_user_tasks(session=session, user_id=user_id)
        response_tasks = [
            TaskResponse(
                id=task.id,
                title=task.title,
                description=task.description,
                completed=task.completed,
                user_id=task.user_id,
                created_at=task.created_at,
                updated_at=task.updated_at
            ) for task in tasks
        ]

        log_operation(
            "GET_USER_TASKS_SUCCESS",
            user_id=authenticated_user_id,
            details={
                "task_count": len(response_tasks),
                "user_id": user_id
            }
        )

        return response_tasks
    except ValueError as e:
        log_security_event(
            "INVALID_USER_ID_FORMAT",
            user_id=authenticated_user_id,
            details={
                "reason": "user_id_conversion_error",
                "error": str(e),
                "path": str(request.url),
                "method": request.method
            }
        )

        raise CustomHTTPException(
            status_code=400,
            error_code=ErrorCode.INVALID_INPUT,
            message="Invalid user ID format"
        )
    except Exception as e:
        log_operation(
            "GET_USER_TASKS_ERROR",
            user_id=authenticated_user_id,
            details={
                "error": str(e),
                "path": str(request.url),
                "method": request.method
            }
        )

        raise CustomHTTPException(
            status_code=500,
            error_code=ErrorCode.INTERNAL_ERROR,
            message="Failed to retrieve tasks"
        )


@router.post("/", response_model=TaskResponse)
async def create_task_endpoint(
    request: Request,
    task_data: TaskCreateRequest,
    authenticated_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Create a new task for a user.

    Args:
        request: FastAPI request object for logging
        task_data: Task creation data
        authenticated_user_id (str): The authenticated user ID verified by auth dependency
        session: Database session dependency

    Returns:
        The created task
    """
    try:
        # Validate input data
        if not task_data.title or len(task_data.title.strip()) == 0:
            raise CustomHTTPException(
                status_code=422,
                error_code=ErrorCode.INVALID_INPUT,
                message="Task title is required"
            )

        if len(task_data.title) > 255:
            raise CustomHTTPException(
                status_code=422,
                error_code=ErrorCode.INVALID_INPUT,
                message="Task title must not exceed 255 characters"
            )

        if task_data.description and len(task_data.description) > 1000:
            raise CustomHTTPException(
                status_code=422,
                error_code=ErrorCode.INVALID_INPUT,
                message="Task description must not exceed 1000 characters"
            )

        # The auth dependency ensures that authenticated_user_id matches the URL user_id
        user_id = int(authenticated_user_id)

        # Log the operation
        log_operation(
            "CREATE_TASK",
            user_id=authenticated_user_id,
            details={
                "path": str(request.url),
                "method": request.method,
                "user_id": user_id,
                "task_title": task_data.title
            }
        )

        task = create_task(session=session, user_id=user_id, task_data=task_data)

        log_operation(
            "CREATE_TASK_SUCCESS",
            user_id=authenticated_user_id,
            details={
                "task_id": task.id,
                "task_title": task.title,
                "user_id": user_id
            }
        )

        return TaskResponse(
            id=task.id,
            title=task.title,
            description=task.description,
            completed=task.completed,
            user_id=task.user_id,
            created_at=task.created_at,
            updated_at=task.updated_at
        )
    except ValueError as e:
        log_security_event(
            "INVALID_USER_ID_FORMAT",
            user_id=authenticated_user_id,
            details={
                "reason": "user_id_conversion_error",
                "error": str(e),
                "path": str(request.url),
                "method": request.method
            }
        )

        raise CustomHTTPException(
            status_code=400,
            error_code=ErrorCode.INVALID_INPUT,
            message="Invalid user ID format"
        )
    except CustomHTTPException:
        # Re-raise custom HTTP exceptions as-is
        raise
    except ValidationError as e:
        log_operation(
            "TASK_CREATION_VALIDATION_ERROR",
            user_id=authenticated_user_id,
            details={
                "validation_errors": e.errors(),
                "path": str(request.url),
                "method": request.method
            }
        )

        raise CustomHTTPException(
            status_code=422,
            error_code=ErrorCode.VALIDATION_ERROR,
            message="Task validation failed",
            details={"errors": e.errors()}
        )
    except Exception as e:
        log_operation(
            "CREATE_TASK_ERROR",
            user_id=authenticated_user_id,
            details={
                "error": str(e),
                "path": str(request.url),
                "method": request.method
            }
        )

        raise CustomHTTPException(
            status_code=500,
            error_code=ErrorCode.INTERNAL_ERROR,
            message="Failed to create task"
        )


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(
    request: Request,
    task_id: int,
    authenticated_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Get a specific task for a user.

    Args:
        request: FastAPI request object for logging
        task_id (int): The ID of the task to retrieve
        authenticated_user_id (str): The authenticated user ID verified by auth dependency
        session: Database session dependency

    Returns:
        The requested task

    Raises:
        HTTPException: If the task is not found
    """
    try:
        # The auth dependency ensures that authenticated_user_id matches the URL user_id
        user_id = int(authenticated_user_id)

        # Log the operation
        log_operation(
            "GET_TASK",
            user_id=authenticated_user_id,
            details={
                "path": str(request.url),
                "method": request.method,
                "user_id": user_id,
                "task_id": task_id
            }
        )

        task = get_task_by_id(session=session, task_id=task_id, user_id=user_id)
        if not task:
            log_security_event(
                "TASK_NOT_FOUND",
                user_id=authenticated_user_id,
                details={
                    "reason": "task_does_not_exist",
                    "user_id": user_id,
                    "task_id": task_id,
                    "path": str(request.url),
                    "method": request.method
                }
            )

            raise CustomHTTPException(
                status_code=404,
                error_code=ErrorCode.RESOURCE_NOT_FOUND,
                message=f"Task with ID {task_id} not found"
            )

        log_operation(
            "GET_TASK_SUCCESS",
            user_id=authenticated_user_id,
            details={
                "task_id": task.id,
                "task_title": task.title,
                "user_id": user_id
            }
        )

        return TaskResponse(
            id=task.id,
            title=task.title,
            description=task.description,
            completed=task.completed,
            user_id=task.user_id,
            created_at=task.created_at,
            updated_at=task.updated_at
        )
    except ValueError as e:
        log_security_event(
            "INVALID_USER_ID_FORMAT",
            user_id=authenticated_user_id,
            details={
                "reason": "user_id_conversion_error",
                "error": str(e),
                "path": str(request.url),
                "method": request.method
            }
        )

        raise CustomHTTPException(
            status_code=400,
            error_code=ErrorCode.INVALID_INPUT,
            message="Invalid user ID format"
        )
    except CustomHTTPException:
        # Re-raise custom HTTP exceptions as-is
        raise
    except Exception as e:
        log_operation(
            "GET_TASK_ERROR",
            user_id=authenticated_user_id,
            details={
                "error": str(e),
                "path": str(request.url),
                "method": request.method
            }
        )

        raise CustomHTTPException(
            status_code=500,
            error_code=ErrorCode.INTERNAL_ERROR,
            message="Failed to retrieve task"
        )


@router.put("/{task_id}", response_model=TaskResponse)
async def update_task_endpoint(
    request: Request,
    task_id: int,
    task_data: TaskUpdateRequest,
    authenticated_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Update a specific task for a user.

    Args:
        request: FastAPI request object for logging
        task_id (int): The ID of the task to update
        task_data: Task update data
        authenticated_user_id (str): The authenticated user ID verified by auth dependency
        session: Database session dependency

    Returns:
        The updated task

    Raises:
        HTTPException: If the task is not found
    """
    try:
        # Validate input data
        if task_data.title and len(task_data.title) > 255:
            raise CustomHTTPException(
                status_code=422,
                error_code=ErrorCode.INVALID_INPUT,
                message="Task title must not exceed 255 characters"
            )

        if task_data.description and len(task_data.description) > 1000:
            raise CustomHTTPException(
                status_code=422,
                error_code=ErrorCode.INVALID_INPUT,
                message="Task description must not exceed 1000 characters"
            )

        # The auth dependency ensures that authenticated_user_id matches the URL user_id
        user_id = int(authenticated_user_id)

        # Log the operation
        log_operation(
            "UPDATE_TASK",
            user_id=authenticated_user_id,
            details={
                "path": str(request.url),
                "method": request.method,
                "user_id": user_id,
                "task_id": task_id
            }
        )

        task = update_task(session=session, task_id=task_id, user_id=user_id, task_data=task_data)
        if not task:
            log_security_event(
                "TASK_UPDATE_NOT_FOUND",
                user_id=authenticated_user_id,
                details={
                    "reason": "task_does_not_exist",
                    "user_id": user_id,
                    "task_id": task_id,
                    "path": str(request.url),
                    "method": request.method
                }
            )

            raise CustomHTTPException(
                status_code=404,
                error_code=ErrorCode.RESOURCE_NOT_FOUND,
                message=f"Task with ID {task_id} not found"
            )

        log_operation(
            "UPDATE_TASK_SUCCESS",
            user_id=authenticated_user_id,
            details={
                "task_id": task.id,
                "task_title": task.title,
                "user_id": user_id
            }
        )

        return TaskResponse(
            id=task.id,
            title=task.title,
            description=task.description,
            completed=task.completed,
            user_id=task.user_id,
            created_at=task.created_at,
            updated_at=task.updated_at
        )
    except ValueError as e:
        log_security_event(
            "INVALID_USER_ID_FORMAT",
            user_id=authenticated_user_id,
            details={
                "reason": "user_id_conversion_error",
                "error": str(e),
                "path": str(request.url),
                "method": request.method
            }
        )

        raise CustomHTTPException(
            status_code=400,
            error_code=ErrorCode.INVALID_INPUT,
            message="Invalid user ID format"
        )
    except CustomHTTPException:
        # Re-raise custom HTTP exceptions as-is
        raise
    except ValidationError as e:
        log_operation(
            "TASK_UPDATE_VALIDATION_ERROR",
            user_id=authenticated_user_id,
            details={
                "validation_errors": e.errors(),
                "path": str(request.url),
                "method": request.method
            }
        )

        raise CustomHTTPException(
            status_code=422,
            error_code=ErrorCode.VALIDATION_ERROR,
            message="Task update validation failed",
            details={"errors": e.errors()}
        )
    except Exception as e:
        log_operation(
            "UPDATE_TASK_ERROR",
            user_id=authenticated_user_id,
            details={
                "error": str(e),
                "path": str(request.url),
                "method": request.method
            }
        )

        raise CustomHTTPException(
            status_code=500,
            error_code=ErrorCode.INTERNAL_ERROR,
            message="Failed to update task"
        )


@router.delete("/{task_id}")
async def delete_task_endpoint(
    request: Request,
    task_id: int,
    authenticated_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Delete a specific task for a user.

    Args:
        request: FastAPI request object for logging
        task_id (int): The ID of the task to delete
        authenticated_user_id (str): The authenticated user ID verified by auth dependency
        session: Database session dependency

    Returns:
        Confirmation of deletion

    Raises:
        HTTPException: If the task is not found
    """
    try:
        # The auth dependency ensures that authenticated_user_id matches the URL user_id
        user_id = int(authenticated_user_id)

        # Log the operation
        log_operation(
            "DELETE_TASK",
            user_id=authenticated_user_id,
            details={
                "path": str(request.url),
                "method": request.method,
                "user_id": user_id,
                "task_id": task_id
            }
        )

        success = delete_task(session=session, task_id=task_id, user_id=user_id)
        if not success:
            log_security_event(
                "TASK_DELETE_NOT_FOUND",
                user_id=authenticated_user_id,
                details={
                    "reason": "task_does_not_exist",
                    "user_id": user_id,
                    "task_id": task_id,
                    "path": str(request.url),
                    "method": request.method
                }
            )

            raise CustomHTTPException(
                status_code=404,
                error_code=ErrorCode.RESOURCE_NOT_FOUND,
                message=f"Task with ID {task_id} not found"
            )

        log_operation(
            "DELETE_TASK_SUCCESS",
            user_id=authenticated_user_id,
            details={
                "task_id": task_id,
                "user_id": user_id
            }
        )

        return {"message": "Task deleted successfully"}
    except ValueError as e:
        log_security_event(
            "INVALID_USER_ID_FORMAT",
            user_id=authenticated_user_id,
            details={
                "reason": "user_id_conversion_error",
                "error": str(e),
                "path": str(request.url),
                "method": request.method
            }
        )

        raise CustomHTTPException(
            status_code=400,
            error_code=ErrorCode.INVALID_INPUT,
            message="Invalid user ID format"
        )
    except CustomHTTPException:
        # Re-raise custom HTTP exceptions as-is
        raise
    except Exception as e:
        log_operation(
            "DELETE_TASK_ERROR",
            user_id=authenticated_user_id,
            details={
                "error": str(e),
                "path": str(request.url),
                "method": request.method
            }
        )

        raise CustomHTTPException(
            status_code=500,
            error_code=ErrorCode.INTERNAL_ERROR,
            message="Failed to delete task"
        )


@router.patch("/{task_id}/complete", response_model=TaskResponse)
async def toggle_task_completion_endpoint(
    request: Request,
    task_id: int,
    authenticated_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Toggle the completion status of a specific task for a user.

    Args:
        request: FastAPI request object for logging
        task_id (int): The ID of the task to update
        authenticated_user_id (str): The authenticated user ID verified by auth dependency
        session: Database session dependency

    Returns:
        The updated task with new completion status

    Raises:
        HTTPException: If the task is not found
    """
    try:
        # The auth dependency ensures that authenticated_user_id matches the URL user_id
        user_id = int(authenticated_user_id)

        # Log the operation
        log_operation(
            "TOGGLE_TASK_COMPLETION",
            user_id=authenticated_user_id,
            details={
                "path": str(request.url),
                "method": request.method,
                "user_id": user_id,
                "task_id": task_id
            }
        )

        task = toggle_task_completion(session=session, task_id=task_id, user_id=user_id)
        if not task:
            log_security_event(
                "TASK_TOGGLE_NOT_FOUND",
                user_id=authenticated_user_id,
                details={
                    "reason": "task_does_not_exist",
                    "user_id": user_id,
                    "task_id": task_id,
                    "path": str(request.url),
                    "method": request.method
                }
            )

            raise CustomHTTPException(
                status_code=404,
                error_code=ErrorCode.RESOURCE_NOT_FOUND,
                message=f"Task with ID {task_id} not found"
            )

        log_operation(
            "TOGGLE_TASK_COMPLETION_SUCCESS",
            user_id=authenticated_user_id,
            details={
                "task_id": task.id,
                "task_title": task.title,
                "completed_status": task.completed,
                "user_id": user_id
            }
        )

        return TaskResponse(
            id=task.id,
            title=task.title,
            description=task.description,
            completed=task.completed,
            user_id=task.user_id,
            created_at=task.created_at,
            updated_at=task.updated_at
        )
    except ValueError as e:
        log_security_event(
            "INVALID_USER_ID_FORMAT",
            user_id=authenticated_user_id,
            details={
                "reason": "user_id_conversion_error",
                "error": str(e),
                "path": str(request.url),
                "method": request.method
            }
        )

        raise CustomHTTPException(
            status_code=400,
            error_code=ErrorCode.INVALID_INPUT,
            message="Invalid user ID format"
        )
    except CustomHTTPException:
        # Re-raise custom HTTP exceptions as-is
        raise
    except Exception as e:
        log_operation(
            "TOGGLE_TASK_COMPLETION_ERROR",
            user_id=authenticated_user_id,
            details={
                "error": str(e),
                "path": str(request.url),
                "method": request.method
            }
        )

        raise CustomHTTPException(
            status_code=500,
            error_code=ErrorCode.INTERNAL_ERROR,
            message="Failed to toggle task completion"
        )