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


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    bcrypt.init_app(app)
    jwt.init_app(app)
    cors.init_app(
        app,
        resources={r"/*": {"origins": "http://localhost:5173"}}
    )

    @app.get("/")
    def home():
        return {
            "message": "Productivity API is running."
        }, 200

    return app