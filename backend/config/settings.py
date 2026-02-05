"""
Application settings module for the Todo Backend application.

This module defines all configurable settings for the application
using Pydantic's BaseSettings with validation.
"""

import os
from typing import Optional
from pydantic import field_validator
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Application settings class that holds all configurable parameters.
    """

    # Application settings
    app_name: str = "Todo Backend"
    app_version: str = "1.0.0"
    environment: str = "development"
    debug: bool = False

    # Database settings
    database_url: str = "postgresql+asyncpg://user:password@localhost/todo_db"

    # JWT settings
    jwt_secret_key: str = "your-default-secret-key-change-in-production"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # API settings
    api_prefix: str = "/api"
    allowed_origins: str = "*"

    # Neon PostgreSQL specific settings
    neon_pool_size: int = 10
    neon_max_overflow: int = 20

    model_config = {
        "env_file": ".env",
        "case_sensitive": True,
        "extra": "ignore"  # Ignore extra fields that might come from env vars
    }

    @field_validator("environment")
    @classmethod
    def validate_environment(cls, v):
        """Validate that the environment is one of the allowed values."""
        allowed_environments = ["development", "staging", "production"]
        if v.lower() not in allowed_environments:
            raise ValueError(f"Environment must be one of: {', '.join(allowed_environments)}")
        return v.lower()

    @field_validator("jwt_secret_key")
    @classmethod
    def validate_jwt_secret_key(cls, v):
        """Validate that the JWT secret key meets minimum security requirements."""
        if not v or len(v) < 32:
            raise ValueError("JWT secret key must be at least 32 characters long for security")
        return v

    @field_validator("access_token_expire_minutes")
    @classmethod
    def validate_access_token_expire_minutes(cls, v):
        """Validate that the access token expiration is reasonable."""
        if v <= 0:
            raise ValueError("Access token expiration must be greater than 0 minutes")
        if v > 10080:  # More than a week
            raise ValueError("Access token expiration should be less than 10080 minutes (1 week)")
        return v

    @field_validator("neon_pool_size", "neon_max_overflow")
    @classmethod
    def validate_pool_sizes(cls, v):
        """Validate that pool sizes are positive integers."""
        if v <= 0:
            raise ValueError("Pool size must be greater than 0")
        if v > 100:
            raise ValueError("Pool size should be less than 100 for optimal performance")
        return v

    def validate_configuration(self):
        """Perform additional runtime validation of the configuration."""
        errors = []

        # Validate database URL format
        if not self.database_url.startswith(("postgresql+", "postgresql+asyncpg")):
            errors.append("Database URL must use postgresql+asyncpg scheme")

        # Validate JWT algorithm
        allowed_algorithms = ["HS256", "HS512", "RS256"]
        if self.jwt_algorithm not in allowed_algorithms:
            errors.append(f"JWT algorithm must be one of: {', '.join(allowed_algorithms)}")

        if errors:
            raise ValueError(f"Configuration validation errors: {'; '.join(errors)}")


# Create a global settings instance
settings = Settings()

# Perform configuration validation on startup
try:
    settings.validate_configuration()
except ValueError as e:
    print(f"Configuration validation error: {e}")
    raise