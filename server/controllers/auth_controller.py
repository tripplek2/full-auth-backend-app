from flask import Blueprint, request
from flask_jwt_extended import create_access_token

from server.extensions import db
from server.models import User
from server.schemas import user_schema
from server.utils.responses import (
    success_response,
    error_response,
)

auth_bp = Blueprint(
    "auth",
    __name__
)

@auth_bp.post("/signup")
def signup():
    """Register a new user."""

    data = request.get_json()

    # Ensure all required fields are provided
    required_fields = ["username", "email", "password"]

    for field in required_fields:
        if not data.get(field):
            return error_response(
                f"{field} is required.",
                400
            )

    # Check if the username already exists
    if User.query.filter_by(username=data["username"]).first():
        return error_response(
            "Username already exists.",
            409
        )

    # Check if the email is already registered
    if User.query.filter_by(email=data["email"]).first():
        return error_response(
            "Email already exists.",
            409
        )

    # Create a new user
    user = User(
        username=data["username"],
        email=data["email"],
    )

    # Hash the password before saving
    user.password = data["password"]

    db.session.add(user)
    db.session.commit()

    return success_response(
        "User registered successfully.",
        user_schema.dump(user),
        201
    )