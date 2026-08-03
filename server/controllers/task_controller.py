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

from server.utils.validators import (validate_task,VALID_STATUSES,
    VALID_PRIORITIES,)
from server.utils.pagination import paginate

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

    # Get pagination parameters
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 10, type=int)

    # Get filter parameters
    status = request.args.get("status")
    priority = request.args.get("priority")

    if status and status not in VALID_STATUSES:
        return error_response(
            "Invalid task status.",
            400
        )

    if priority and priority not in VALID_PRIORITIES:
        return error_response(
            "Invalid task priority.",
            400
        )

    # Base query
    query = Task.query.filter_by(user_id=user_id)

    # Filter by status
    if status:
        query = query.filter(Task.status == status)

    # Filter by priority
    if priority:
        query = query.filter(Task.priority == priority)

    # Paginate results
    pagination = paginate(query, page, per_page)

    return success_response(
        "Tasks retrieved successfully.",
        {
            "tasks": tasks_schema.dump(pagination.items),
            "pagination": {
                "page": pagination.page,
                "per_page": pagination.per_page,
                "total": pagination.total,
                "pages": pagination.pages,
                "has_next": pagination.has_next,
                "has_prev": pagination.has_prev,
            },
        },
    )

@task_bp.get("/tasks/<int:task_id>")
@jwt_required()
def get_task(task_id):
    """Return a single task."""

    # Get authenticated user
    user_id = int(get_jwt_identity())

    # Find the user's task
    task = Task.query.filter_by(
        id=task_id,
        user_id=user_id
    ).first()

    if not task:
        return error_response(
            "Task not found.",
            404
        )

    return success_response(
        "Task retrieved successfully.",
        task_schema.dump(task)
    )

@task_bp.patch("/tasks/<int:task_id>")
@jwt_required()
def update_task(task_id):
    """Update a task."""

    # Get authenticated user
    user_id = int(get_jwt_identity())

    task = Task.query.filter_by(
    id=task_id,
    user_id=user_id
    ).first()

    if not task:
        return error_response(
            "Task not found.",
            404
        )

    data = request.get_json() or {}

    error = validate_task(
    data,
    partial=True
    )

    if error:
        return error_response(
            error,
            400
        )

    if "due_date" in data:

        if data["due_date"]:
            try:
                task.due_date = datetime.strptime(
                    data["due_date"],
                    "%Y-%m-%d"
                ).date()

            except ValueError:
                return error_response(
                    "Due date must be in YYYY-MM-DD format.",
                    400
                )

        else:
            task.due_date = None

    if "title" in data:
        task.title = data["title"]

    if "description" in data:
        task.description = data["description"]

    if "status" in data:
        task.status = data["status"]

    if "priority" in data:
        task.priority = data["priority"]

    try:
        db.session.commit()

    except Exception:
        db.session.rollback()

        return error_response(
            "Failed to update task.",
            500
        )

    return success_response(
    "Task updated successfully.",
    task_schema.dump(task)
)

@task_bp.delete("/tasks/<int:task_id>")
@jwt_required()
def delete_task(task_id):
    """Delete a task."""

    # Get authenticated user
    user_id = int(get_jwt_identity())

    # Find the user's task
    task = Task.query.filter_by(
        id=task_id,
        user_id=user_id,
    ).first()

    if not task:
        return error_response(
            "Task not found.",
            404,
        )

    try:
        db.session.delete(task)
        db.session.commit()

    except Exception:
        db.session.rollback()

        return error_response(
            "Failed to delete task.",
            500,
        )

    return success_response(
        "Task deleted successfully.",
    )


