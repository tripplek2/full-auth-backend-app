from flask import Blueprint
from flask import request

from flask_jwt_extended import create_access_token

from server.extensions import db

from server.models import User

from server.schemas import user_schema

auth_bp = Blueprint(
    "auth",
    __name__
)

@auth_bp.post("/signup")
def signup():
    pass