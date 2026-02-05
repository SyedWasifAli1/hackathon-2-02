"""
Constants module for authentication-related values in the Todo Backend application.

This module defines all constant values used in the authentication system.
"""

# JWT token constants
JWT_ALGORITHM_HS256 = "HS256"
JWT_ALGORITHM_RS256 = "RS256"

# Default token expiration times (in minutes)
DEFAULT_ACCESS_TOKEN_EXPIRE_MINUTES = 30
DEFAULT_REFRESH_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # 7 days

# Header names
AUTHORIZATION_HEADER = "Authorization"
BEARER_PREFIX = "Bearer "

# Token claims
USER_ID_CLAIM = "user_id"
SUBJECT_CLAIM = "sub"
EXPIRATION_CLAIM = "exp"
ISSUED_AT_CLAIM = "iat"
ISSUER_CLAIM = "iss"

# Error messages
INVALID_CREDENTIALS_ERROR = "Could not validate credentials"
TOKEN_EXPIRED_ERROR = "Token has expired"
INVALID_TOKEN_ERROR = "Invalid token"
MISSING_TOKEN_ERROR = "Missing token"
INSUFFICIENT_PERMISSIONS_ERROR = "Insufficient permissions"

# Security constants
MIN_SECRET_KEY_LENGTH = 32
DEFAULT_HASHING_ALGORITHM = "sha256"

# Better Auth specific constants
BETTER_AUTH_ISSUER = "better-auth"
BETTER_AUTH_JWT_SECRET_ENV = "BETTER_AUTH_JWT_SECRET"