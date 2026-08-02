from flask import Flask

from server.config import Config
from server.extensions import (
    db,
    migrate,
    bcrypt,
    jwt,
    cors,
)

from server.routes import register_routes


def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__)

    app.config.from_object(Config)

    # Initialize Flask extensions
    db.init_app(app)
    migrate.init_app(app, db)
    bcrypt.init_app(app)
    jwt.init_app(app)

    # JWT error handlers
    @jwt.unauthorized_loader
    def unauthorized_callback(error):
        """Handle missing JWT."""
        return {
            "success": False,
            "message": "Authorization token is required."
        }, 401


    @jwt.invalid_token_loader
    def invalid_token_callback(error):
        """Handle invalid JWT."""
        return {
            "success": False,
            "message": "Invalid authentication token."
        }, 422


    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_payload):
        """Handle expired JWT."""
        return {
            "success": False,
            "message": "Authentication token has expired."
        }, 401



    cors.init_app(
        app,
        resources={r"/*": {"origins": "*"}}
    )

    # Register application routes
    register_routes(app)

    @app.get("/")
    def home():
        return {
            "message": "Productivity API is running."
        }, 200

    return app