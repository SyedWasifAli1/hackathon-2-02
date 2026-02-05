"""
Main application entry point for the Todo Backend application.

This module sets up the FastAPI application, registers routes,
configures middleware, error handlers, and logging.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import logging
import sys
from typing import Dict, Any

from config.settings import settings
from routes.tasks import router as tasks_router
from utils.error_handlers import (
    CustomHTTPException,
    handle_validation_error,
    log_security_event,
    log_operation
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan event handler for application startup and shutdown.

    Args:
        app (FastAPI): The FastAPI application instance
    """
    # Configure logging
    logging.basicConfig(
        level=logging.INFO if settings.debug else logging.WARNING,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler("app.log")  # Log to file as well
        ]
    )

    # Startup
    logging.info(f"Starting {settings.app_name} v{settings.app_version}")
    log_operation("APPLICATION_STARTUP", details={"environment": settings.environment})

    # Initialize database connections, caches, etc. here

    yield  # Application runs during this yield

    # Shutdown
    log_operation("APPLICATION_SHUTDOWN", details={"reason": "lifespan ended"})
    logging.info(f"Shutting down {settings.app_name}")


def create_app() -> FastAPI:
    """
    Create and configure the FastAPI application.

    Returns:
        FastAPI: Configured FastAPI application instance
    """
    # Create FastAPI app with lifespan and metadata
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description="Todo Backend API for managing user tasks",
        lifespan=lifespan,
        debug=settings.debug
    )

    # Configure CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[settings.allowed_origins] if settings.allowed_origins != "*" else ["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
        # Additional security headers can be added here
    )

    # Include routers with their prefixes
    app.include_router(tasks_router, prefix="/api")

    # Health check endpoint
    @app.get("/health")
    async def health_check():
        return {"status": "healthy", "version": settings.app_version}

    # Global exception handlers
    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request, exc):
        """Handle validation errors globally."""
        log_security_event(
            "VALIDATION_ERROR",
            details={
                "path": str(request.url),
                "method": request.method,
                "errors": exc.errors()
            }
        )

        return JSONResponse(
            status_code=422,
            content={
                "success": False,
                "error": "VALIDATION_ERROR",
                "message": "Request validation failed",
                "details": {"errors": exc.errors()}
            }
        )

    @app.exception_handler(CustomHTTPException)
    async def custom_http_exception_handler(request, exc):
        """Handle custom HTTP exceptions."""
        # Log security events for certain types of errors
        if exc.status_code in [401, 403]:  # Unauthorized or Forbidden
            log_security_event(
                "ACCESS_VIOLATION",
                details={
                    "path": str(request.url),
                    "method": request.method,
                    "status_code": exc.status_code,
                    "error_code": exc.detail.get("error_code") if isinstance(exc.detail, dict) else str(exc.detail)
                }
            )

        return JSONResponse(
            status_code=exc.status_code,
            content=exc.detail
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(request, exc):
        """Handle general exceptions."""
        log_operation(
            "GENERAL_EXCEPTION",
            details={
                "path": str(request.url),
                "method": request.method,
                "error": str(exc),
                "error_type": type(exc).__name__
            }
        )

        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "error": "INTERNAL_ERROR",
                "message": "An internal server error occurred",
                "details": {"error": str(exc)} if settings.debug else {}
            }
        )

    # Register exception handlers after they are defined
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(CustomHTTPException, custom_http_exception_handler)

    return app


# Create the main application instance
app = create_app()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.environment == "development"
    )
