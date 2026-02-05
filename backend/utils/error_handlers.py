"""
Error handling utilities for the Todo Backend application.

This module provides consistent error response formats and custom exception classes
for the application.
"""

from typing import Optional
from fastapi import HTTPException, status
from pydantic import BaseModel
from enum import Enum
import logging


class ErrorCode(str, Enum):
    """Enumeration of error codes for consistent error handling."""

    # Authentication errors
    AUTHENTICATION_FAILED = "AUTHENTICATION_FAILED"
    INVALID_CREDENTIALS = "INVALID_CREDENTIALS"
    TOKEN_EXPIRED = "TOKEN_EXPIRED"
    UNAUTHORIZED_ACCESS = "UNAUTHORIZED_ACCESS"

    # Authorization errors
    FORBIDDEN_ACCESS = "FORBIDDEN_ACCESS"
    INSUFFICIENT_PERMISSIONS = "INSUFFICIENT_PERMISSIONS"

    # Resource errors
    RESOURCE_NOT_FOUND = "RESOURCE_NOT_FOUND"
    RESOURCE_ALREADY_EXISTS = "RESOURCE_ALREADY_EXISTS"
    RESOURCE_INVALID = "RESOURCE_INVALID"

    # Validation errors
    VALIDATION_ERROR = "VALIDATION_ERROR"
    INVALID_INPUT = "INVALID_INPUT"

    # System errors
    INTERNAL_ERROR = "INTERNAL_ERROR"
    SERVICE_UNAVAILABLE = "SERVICE_UNAVAILABLE"


class ErrorResponse(BaseModel):
    """Standardized error response model."""

    success: bool = False
    error: str
    error_code: ErrorCode
    message: str
    details: Optional[dict] = None


def create_error_response(
    error_code: ErrorCode,
    message: str,
    details: Optional[dict] = None
) -> ErrorResponse:
    """
    Create a standardized error response.

    Args:
        error_code: The error code from ErrorCode enum
        message: Human-readable error message
        details: Optional additional error details

    Returns:
        ErrorResponse: Standardized error response object
    """
    return ErrorResponse(
        error_code=error_code,
        message=message,
        details=details
    )


class CustomHTTPException(HTTPException):
    """Custom HTTP exception with standardized error response format."""

    def __init__(
        self,
        status_code: int,
        error_code: ErrorCode,
        message: str,
        details: Optional[dict] = None
    ):
        """
        Initialize the custom HTTP exception.

        Args:
            status_code: HTTP status code
            error_code: Error code from ErrorCode enum
            message: Human-readable error message
            details: Optional additional error details
        """
        error_response = create_error_response(error_code, message, details)

        super().__init__(
            status_code=status_code,
            detail=error_response.dict()
        )


def handle_validation_error(detail: str) -> CustomHTTPException:
    """Handle validation errors with standardized response."""
    return CustomHTTPException(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        error_code=ErrorCode.VALIDATION_ERROR,
        message="Validation error occurred",
        details={"validation_error": detail}
    )


def handle_resource_not_found(resource_type: str, resource_id: str) -> CustomHTTPException:
    """Handle resource not found errors with standardized response."""
    return CustomHTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        error_code=ErrorCode.RESOURCE_NOT_FOUND,
        message=f"{resource_type} with ID {resource_id} not found",
        details={
            "resource_type": resource_type,
            "resource_id": resource_id
        }
    )


def handle_unauthorized_access(message: str = "Unauthorized access") -> CustomHTTPException:
    """Handle unauthorized access errors with standardized response."""
    return CustomHTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        error_code=ErrorCode.UNAUTHORIZED_ACCESS,
        message=message
    )


def handle_forbidden_access(message: str = "Forbidden access") -> CustomHTTPException:
    """Handle forbidden access errors with standardized response."""
    return CustomHTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        error_code=ErrorCode.FORBIDDEN_ACCESS,
        message=message
    )


def log_security_event(event_type: str, user_id: Optional[str] = None, details: Optional[dict] = None):
    """Log security-related events."""
    logger = logging.getLogger(__name__)

    log_msg = f"SECURITY EVENT: {event_type}"
    if user_id:
        log_msg += f" - User ID: {user_id}"
    if details:
        log_msg += f" - Details: {details}"

    logger.warning(log_msg)


def log_operation(operation: str, user_id: Optional[str] = None, details: Optional[dict] = None):
    """Log important operations."""
    logger = logging.getLogger(__name__)

    log_msg = f"OPERATION: {operation}"
    if user_id:
        log_msg += f" - User ID: {user_id}"
    if details:
        log_msg += f" - Details: {details}"

    logger.info(log_msg)