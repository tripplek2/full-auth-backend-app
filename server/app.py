from flask import Flask

from server.models import User, Task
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