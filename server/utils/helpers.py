"""
Reusable helper functions.
"""

from server.models import Task


def get_user_task(task_id, user_id):
    """
    Return a task that belongs to the authenticated user.

    Args:
        task_id (int): Task ID.
        user_id (int): Authenticated user ID.

    Returns:
        Task | None
    """

    return Task.query.filter_by(
        id=task_id,
        user_id=user_id,
    ).first()