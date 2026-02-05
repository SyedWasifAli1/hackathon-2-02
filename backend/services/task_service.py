from typing import List, Optional
from sqlmodel import select, Session
from models import Task, TaskCreateRequest, TaskUpdateRequest
from datetime import datetime


def create_task(session: Session, user_id: int, task_data: TaskCreateRequest) -> Task:
    """
    Create a new task for a user.

    Args:
        session: Database session
        user_id: ID of the user creating the task
        task_data: Task creation data

    Returns:
        Created Task object
    """
    task = Task(
        title=task_data.title,
        description=task_data.description,
        completed=task_data.completed,
        user_id=user_id
    )
    session.add(task)
    session.commit()
    session.refresh(task)
    return task


def get_user_tasks(session: Session, user_id: int) -> List[Task]:
    """
    Get all tasks for a specific user.

    Args:
        session: Database session
        user_id: ID of the user whose tasks to retrieve

    Returns:
        List of Task objects for the user
    """
    statement = select(Task).where(Task.user_id == user_id)
    tasks = session.exec(statement).all()
    return tasks


def get_task_by_id(session: Session, task_id: int, user_id: int) -> Optional[Task]:
    """
    Get a specific task by its ID for a specific user.

    Args:
        session: Database session
        task_id: ID of the task to retrieve
        user_id: ID of the user who owns the task

    Returns:
        Task object if found and belongs to user, None otherwise
    """
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    task = session.exec(statement).first()
    return task


def update_task(session: Session, task_id: int, user_id: int, task_data: TaskUpdateRequest) -> Optional[Task]:
    """
    Update a specific task for a user.

    Args:
        session: Database session
        task_id: ID of the task to update
        user_id: ID of the user who owns the task
        task_data: Task update data

    Returns:
        Updated Task object if successful, None if task not found
    """
    task = get_task_by_id(session, task_id, user_id)
    if not task:
        return None

    # Update only fields that are provided in the request
    if task_data.title is not None:
        task.title = task_data.title
    if task_data.description is not None:
        task.description = task_data.description
    if task_data.completed is not None:
        task.completed = task_data.completed

    task.updated_at = datetime.utcnow()

    session.add(task)
    session.commit()
    session.refresh(task)
    return task


def toggle_task_completion(session: Session, task_id: int, user_id: int) -> Optional[Task]:
    """
    Toggle the completion status of a task.

    Args:
        session: Database session
        task_id: ID of the task to update
        user_id: ID of the user who owns the task

    Returns:
        Updated Task object if successful, None if task not found
    """
    task = get_task_by_id(session, task_id, user_id)
    if not task:
        return None

    task.completed = not task.completed
    task.updated_at = datetime.utcnow()

    session.add(task)
    session.commit()
    session.refresh(task)
    return task


def delete_task(session: Session, task_id: int, user_id: int) -> bool:
    """
    Delete a specific task for a user.

    Args:
        session: Database session
        task_id: ID of the task to delete
        user_id: ID of the user who owns the task

    Returns:
        True if deletion was successful, False if task not found
    """
    task = get_task_by_id(session, task_id, user_id)
    if not task:
        return False

    session.delete(task)
    session.commit()
    return True