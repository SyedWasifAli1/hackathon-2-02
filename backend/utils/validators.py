from typing import Any, Optional
from pydantic import ValidationError
import re


def validate_task_title(title: str) -> bool:
    """
    Validate task title according to business rules.

    Args:
        title: The task title to validate

    Returns:
        bool: True if valid, False otherwise

    Validation rules:
    - Must be between 1 and 255 characters
    - Cannot be empty or whitespace only
    """
    if not title or not isinstance(title, str):
        return False

    title = title.strip()

    if len(title) == 0:
        return False

    if len(title) > 255:
        return False

    return True


def validate_task_description(description: Optional[str]) -> bool:
    """
    Validate task description according to business rules.

    Args:
        description: The task description to validate (can be None)

    Returns:
        bool: True if valid or None, False otherwise

    Validation rules:
    - If provided, must be between 1 and 1000 characters
    - Can be None (optional field)
    """
    if description is None:
        return True

    if not isinstance(description, str):
        return False

    if len(description) == 0:
        return True  # Empty string is treated as None

    if len(description) > 1000:
        return False

    return True


def validate_completed_field(completed: Any) -> bool:
    """
    Validate the completed field according to business rules.

    Args:
        completed: The completed value to validate

    Returns:
        bool: True if valid, False otherwise

    Validation rules:
    - Must be a boolean value (True or False)
    """
    return isinstance(completed, bool)


def validate_user_id(user_id: str) -> bool:
    """
    Validate user ID according to business rules.

    Args:
        user_id: The user ID to validate

    Returns:
        bool: True if valid, False otherwise

    Validation rules:
    - Must be a non-empty string
    - Should match expected user ID format (basic validation)
    """
    if not user_id or not isinstance(user_id, str):
        return False

    user_id = user_id.strip()

    if len(user_id) == 0:
        return False

    # Basic validation: user_id should not be too long and should be alphanumeric with common separators
    if len(user_id) > 100:
        return False

    # Allow alphanumeric, hyphens, underscores, and dots
    if not re.match(r'^[a-zA-Z0-9._-]+$', user_id):
        return False

    return True


def validate_uuid_format(uuid_str: str) -> bool:
    """
    Validate UUID format according to standard UUID patterns.

    Args:
        uuid_str: The UUID string to validate

    Returns:
        bool: True if valid UUID format, False otherwise
    """
    if not uuid_str or not isinstance(uuid_str, str):
        return False

    # Standard UUID format: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
    uuid_pattern = r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$'

    return bool(re.match(uuid_pattern, uuid_str, re.IGNORECASE))


def sanitize_input(input_str: Optional[str]) -> Optional[str]:
    """
    Sanitize input string by removing potentially harmful characters.

    Args:
        input_str: The input string to sanitize

    Returns:
        Optional[str]: Sanitized string or None if input was None
    """
    if input_str is None:
        return None

    if not isinstance(input_str, str):
        return None

    # Remove potentially dangerous characters/sequences
    sanitized = input_str.replace('\0', '')  # Null bytes
    sanitized = sanitized.replace('<script', '&lt;script')  # Basic XSS prevention

    return sanitized


def validate_and_sanitize_task_data(
    title: str,
    description: Optional[str] = None,
    completed: bool = False
) -> dict:
    """
    Validate and sanitize all task data fields.

    Args:
        title: Task title
        description: Task description (optional)
        completed: Completion status

    Returns:
        dict: Dictionary with validation results and sanitized data

    Raises:
        ValueError: If any field fails validation
    """
    result = {
        'is_valid': True,
        'errors': [],
        'sanitized_data': {}
    }

    # Validate title
    if not validate_task_title(title):
        result['is_valid'] = False
        result['errors'].append('Title must be 1-255 characters and not empty')
    else:
        result['sanitized_data']['title'] = title.strip()

    # Validate description
    if not validate_task_description(description):
        result['is_valid'] = False
        result['errors'].append('Description must be 1-1000 characters if provided')
    else:
        if description:
            result['sanitized_data']['description'] = sanitize_input(description)
        else:
            result['sanitized_data']['description'] = None

    # Validate completed field
    if not validate_completed_field(completed):
        result['is_valid'] = False
        result['errors'].append('Completed field must be a boolean value')
    else:
        result['sanitized_data']['completed'] = completed

    return result