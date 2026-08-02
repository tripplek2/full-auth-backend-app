from flask import Blueprint
from flask import request
from datetime import datetime

from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity,
)

from server.extensions import db
from server.models import Task

from server.schemas import (
    task_schema,
    tasks_schema,
)

from server.utils.responses import (
    success_response,
    error_response,
)

from server.utils.validators import validate_task

# Task blueprint
task_bp = Blueprint("tasks", __name__)


@task_bp.post("/tasks")
@jwt_required()
def create_task():
    """Create a new task."""

    data = request.get_json() or {}

    error = validate_task(data)

    if error:
        return error_response(error, 400)

    # Get authenticated user
    user_id = get_jwt_identity()

    due_date = None

    if data.get("due_date"):
        try:
            due_date = datetime.strptime(
                data["due_date"],
                "%Y-%m-%d"
            ).date()
        except ValueError:
            return error_response(
                "Due date must be in YYYY-MM-DD format.",
                400
            )

    task = Task(
        title=data["title"],
        description=data["description"],
        status=data.get("status", "Pending"),
        priority=data.get("priority", "Medium"),
        due_date=due_date,
        user_id=user_id,
    )

    try:
        db.session.add(task)
        db.session.commit()

    except Exception:
        db.session.rollback()

        return error_response(
            "Failed to create task.",
            500,
        )

    return success_response(
        "Task created successfully.",
        task_schema.dump(task),
        201,
    )

@task_bp.get("/tasks")
@jwt_required()
def get_tasks():
    """Return all tasks for the authenticated user."""

    # Get the authenticated user's ID
    user_id = int(get_jwt_identity())

    # Fetch only this user's tasks
    tasks = Task.query.filter_by(user_id=user_id).all()

    return success_response(
        "Tasks retrieved successfully.",
        tasks_schema.dump(tasks),
    )

