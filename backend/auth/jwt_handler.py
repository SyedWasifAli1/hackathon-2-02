"""
JWT handler utilities module for the Todo Backend application.

This module provides functions for creating, decoding, and validating JWT tokens
used in the authentication system.
"""

from datetime import datetime, timedelta
from typing import Optional, Dict, Any
import jwt
from fastapi import HTTPException, status

from config.settings import settings
from auth.constants import (
    JWT_ALGORITHM_HS256,
    USER_ID_CLAIM,
    EXPIRATION_CLAIM,
    ISSUED_AT_CLAIM,
    INVALID_CREDENTIALS_ERROR,
    TOKEN_EXPIRED_ERROR,
    INVALID_TOKEN_ERROR,
    MIN_SECRET_KEY_LENGTH
)


def create_access_token(data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
    """
    Create a new access token with the provided data.

    Args:
        data (Dict[str, Any]): Data to encode in the token
        expires_delta (Optional[timedelta]): Expiration time for the token

    Returns:
        str: Encoded JWT token
    """
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.access_token_expire_minutes)

    to_encode.update({EXPIRATION_CLAIM: expire.timestamp()})
    to_encode.update({ISSUED_AT_CLAIM: datetime.utcnow().timestamp()})

    encoded_jwt = jwt.encode(to_encode, settings.jwt_secret_key, algorithm=JWT_ALGORITHM_HS256)
    return encoded_jwt


def decode_jwt_token(token: str) -> Optional[Dict[str, Any]]:
    """
    Decode a JWT token and return the payload if valid.

    Args:
        token (str): JWT token to decode

    Returns:
        Optional[Dict[str, Any]]: Decoded token payload or None if invalid
    """
    try:
        # Verify the token using the secret key and algorithm
        payload = jwt.decode(
            token,
            settings.jwt_secret_key,
            algorithms=[JWT_ALGORITHM_HS256]
        )

        # Check if the token has expired
        exp_timestamp = payload.get(EXPIRATION_CLAIM)
        if exp_timestamp:
            if datetime.fromtimestamp(exp_timestamp) < datetime.utcnow():
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail=TOKEN_EXPIRED_ERROR
                )

        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=TOKEN_EXPIRED_ERROR
        )
    except jwt.JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=INVALID_TOKEN_ERROR
        )
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=INVALID_CREDENTIALS_ERROR
        )


def verify_token(token: str) -> Optional[Dict[str, Any]]:
    """
    Verify a JWT token and return the decoded payload if valid.

    Args:
        token (str): JWT token to verify

    Returns:
        Optional[Dict[str, Any]]: Decoded token payload or None if invalid
    """
    return decode_jwt_token(token)


def decode_user_id_from_token(token: str) -> Optional[int]:
    """
    Extract the user ID from a JWT token.

    Args:
        token (str): JWT token to decode

    Returns:
        Optional[int]: User ID if found and valid, None otherwise
    """
    payload = verify_token(token)
    if payload:
        user_id = payload.get(USER_ID_CLAIM)
        if user_id is not None:
            return int(user_id)
    return None


def is_valid_token(token: str) -> bool:
    """
    Check if a JWT token is valid without returning the payload.

    Args:
        token (str): JWT token to validate

    Returns:
        bool: True if token is valid, False otherwise
    """
    try:
        verify_token(token)
        return True
    except HTTPException:
        return False
    except Exception:
        return False


def validate_secret_key_strength(secret_key: str) -> bool:
    """
    Validate that the secret key meets minimum security requirements.

    Args:
        secret_key (str): Secret key to validate

    Returns:
        bool: True if key meets requirements, False otherwise
    """
    if len(secret_key) < MIN_SECRET_KEY_LENGTH:
        return False

    # Additional checks could be added here (e.g., character variety)
    return True


# Initialize with validation
if not validate_secret_key_strength(settings.jwt_secret_key):
    raise ValueError(
        f"JWT secret key is not strong enough. "
        f"Minimum length is {MIN_SECRET_KEY_LENGTH} characters."
    )