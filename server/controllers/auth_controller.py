from flask import Blueprint, request
from flask_jwt_extended import (jwt_required,
    get_jwt_identity,create_access_token)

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

@auth_bp.post("/login")
def login():
    """Authenticate a user and return a JWT."""

    data = request.get_json()

    # Ensure email and password are provided
    if not data.get("email") or not data.get("password"):
        return error_response(
            "Email and password are required.",
            400
        )

    # Find the user by email
    user = User.query.filter_by(email=data["email"]).first()

    # Validate the user's credentials
    if not user or not user.check_password(data["password"]):
        return error_response(
            "Invalid email or password.",
            401
        )

    # Generate a JWT for the authenticated user
    access_token = create_access_token(identity=str(user.id))

    return success_response(
        "Login successful.",
        {
            "access_token": access_token,
            "user": user_schema.dump(user)
        },
        200
    )

@auth_bp.get("/me")
@jwt_required()
def me():
    """Return the authenticated user's profile."""

    # Get the current user's ID from the JWT
    user_id = int(get_jwt_identity())

    user = User.query.get(user_id)

    if not user:
        return error_response(
            "User not found.",
            404
        )

    return success_response(
        "User retrieved successfully.",
        user_schema.dump(user)
    )