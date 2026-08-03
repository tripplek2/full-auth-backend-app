"""
Database helper functions.
"""

from server.extensions import db


def commit_changes():
    """
    Commit database changes.

    Returns:
        bool: True if successful, otherwise False.
    """

    try:
        db.session.commit()
        return True

    except Exception:
        db.session.rollback()
        return False