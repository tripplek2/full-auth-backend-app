"""
Register all application routes.
"""

from server.controllers.auth_controller import auth_bp


def register_routes(app):
    """Register all application blueprints."""

    # Authentication routes
    app.register_blueprint(auth_bp, url_prefix="/api")