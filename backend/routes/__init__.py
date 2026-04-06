"""
routes/__init__.py - Register All Blueprints
=============================================
This file collects all route blueprints and provides
a single function to register them with the Flask app.
"""

from routes.auth import auth_bp
from routes.predict import predict_bp
from routes.history import history_bp
from routes.stats import stats_bp
from routes.quiz import quiz_bp


def register_routes(app):
    """Register all API route blueprints with the Flask app."""
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(predict_bp, url_prefix="/api/predict")
    app.register_blueprint(history_bp, url_prefix="/api/history")
    app.register_blueprint(stats_bp, url_prefix="/api/stats")
    app.register_blueprint(quiz_bp, url_prefix="/api/quiz")
