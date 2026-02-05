"""
Database configuration module for the Todo Backend application.

This module sets up the async database engine and session management
for the Neon PostgreSQL database using SQLModel.
"""

from sqlmodel import create_engine, Session
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
import os
from typing import AsyncGenerator

# Get database URL from environment variable or use default
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://user:password@localhost/todo_db")

# Create async engine
async_engine = create_async_engine(DATABASE_URL)

# Create async session maker
AsyncSessionLocal = sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False
)

def get_db_session() -> AsyncSession:
    """
    Get database session for sync operations.
    """
    with Session(async_engine) as session:
        yield session

def get_session() -> Session:
    """
    Get database session for sync operations.
    """
    with Session(async_engine) as session:
        yield session

async def get_async_db() -> AsyncGenerator[AsyncSession, None]:
    """
    Get async database session for async operations.

    Yields:
        AsyncSession: An async database session
    """
    async with AsyncSessionLocal() as session:
        yield session