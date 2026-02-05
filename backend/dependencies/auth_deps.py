from typing import Optional
from fastapi import Depends, HTTPException, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt
from jwt.exceptions import InvalidTokenError
from sqlmodel.ext.asyncio.session import AsyncSession
import logging

from auth.jwt_handler import decode_jwt_token
from config.settings import settings
from db import get_session
from utils.error_handlers import log_security_event, log_operation

security = HTTPBearer()

def get_current_user_id(
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> str:
    """
    Extract and validate the user ID from the JWT token in the Authorization header.

    Args:
        request: FastAPI request object containing the path parameters
        credentials: Bearer token from Authorization header

    Returns:
        str: The user ID extracted from the JWT token

    Raises:
        HTTPException: If token is invalid, expired, or user_id doesn't match URL
    """
    token = credentials.credentials
    user_id = None

    try:
        payload = decode_jwt_token(token)
        user_id = payload.get("user_id")

        if user_id is None:
            log_security_event(
                "AUTHENTICATION_FAILED",
                details={
                    "reason": "missing_user_id_in_token",
                    "path": str(request.url),
                    "method": request.method
                }
            )

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={
                    "success": False,
                    "error": "INVALID_CREDENTIALS",
                    "message": "Could not validate credentials: Missing user_id in token"
                }
            )

        # Verify that the user_id in the token matches the user_id in the URL path
        # This enforces data isolation between users
        url_user_id = request.path_params.get("user_id")
        if url_user_id and str(user_id) != str(url_user_id):
            log_security_event(
                "UNAUTHORIZED_ACCESS_ATTEMPT",
                user_id=user_id,
                details={
                    "reason": "user_id_mismatch",
                    "token_user_id": str(user_id),
                    "url_user_id": str(url_user_id),
                    "path": str(request.url),
                    "method": request.method
                }
            )

            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail={
                    "success": False,
                    "error": "FORBIDDEN_ACCESS",
                    "message": "Access denied: User ID in token does not match URL parameter"
                }
            )

        # Log successful authentication
        log_operation(
            "AUTHENTICATION_SUCCESS",
            user_id=user_id,
            details={
                "path": str(request.url),
                "method": request.method
            }
        )

        return user_id

    except InvalidTokenError:
        log_security_event(
            "AUTHENTICATION_FAILED",
            user_id=user_id,
            details={
                "reason": "invalid_token",
                "path": str(request.url),
                "method": request.method
            }
        )

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "success": False,
                "error": "INVALID_CREDENTIALS",
                "message": "Could not validate credentials: Invalid token"
            }
        )
    except jwt.ExpiredSignatureError:
        log_security_event(
            "AUTHENTICATION_FAILED",
            user_id=user_id,
            details={
                "reason": "expired_token",
                "path": str(request.url),
                "method": request.method
            }
        )

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "success": False,
                "error": "TOKEN_EXPIRED",
                "message": "Could not validate credentials: Token has expired"
            }
        )
    except Exception as e:
        log_security_event(
            "AUTHENTICATION_FAILED",
            user_id=user_id,
            details={
                "reason": "unexpected_error",
                "error": str(e),
                "path": str(request.url),
                "method": request.method
            }
        )

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "success": False,
                "error": "INVALID_CREDENTIALS",
                "message": f"Could not validate credentials: {str(e)}"
            }
        )


def verify_user_access(
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> str:
    """
    Verify that the user has valid access by checking their JWT token.

    Args:
        request: FastAPI request object
        credentials: Bearer token from Authorization header

    Returns:
        str: The user ID from the validated token

    Raises:
        HTTPException: If token validation fails
    """
    token = credentials.credentials
    user_id = None

    try:
        payload = decode_jwt_token(token)
        user_id = payload.get("user_id")

        if user_id is None:
            log_security_event(
                "AUTHENTICATION_FAILED",
                details={
                    "reason": "missing_user_id_in_token",
                    "path": str(request.url),
                    "method": request.method
                }
            )

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={
                    "success": False,
                    "error": "INVALID_CREDENTIALS",
                    "message": "Invalid token: Missing user_id"
                }
            )

        # Log successful authentication
        log_operation(
            "AUTHENTICATION_SUCCESS",
            user_id=user_id,
            details={
                "path": str(request.url),
                "method": request.method
            }
        )

        return user_id

    except InvalidTokenError:
        log_security_event(
            "AUTHENTICATION_FAILED",
            user_id=user_id,
            details={
                "reason": "invalid_token",
                "path": str(request.url),
                "method": request.method
            }
        )

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "success": False,
                "error": "INVALID_CREDENTIALS",
                "message": "Invalid token: Could not decode"
            }
        )


def require_authenticated_user(
    user_id: str = Depends(get_current_user_id)
) -> str:
    """
    A dependency that requires the user to be authenticated.

    Args:
        user_id: The user ID validated by get_current_user_id dependency

    Returns:
        str: The authenticated user ID
    """
    return user_id