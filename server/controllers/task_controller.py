from flask import Blueprint
from flask import request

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

# Task blueprint
task_bp = Blueprint("tasks", __name__)


@task_bp.post("/tasks")
@jwt_required()
def create_task():
    """Create a new task."""

