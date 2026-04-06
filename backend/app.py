"""
app.py - Flask Application Factory
====================================
Creates and configures the Flask application.
Uses the "factory pattern" so the app can be easily
configured for development, testing, or production.

Run with:
    cd backend
    python app.py
"""

from flask import Flask
from flask_cors import CORS

from config import Config
from extensions import db, jwt, bcrypt
from routes import register_routes


def create_app():
    """Create and configure the Flask application."""

    app = Flask(__name__)
    app.config.from_object(Config)

    # ── Initialize Extensions ──
    db.init_app(app)
    jwt.init_app(app)
    bcrypt.init_app(app)

    # ── CORS: Allow React frontend to make API calls ──
    # In development: React runs on port 5173 (Vite)
    # In production: update this to your actual frontend URL
    CORS(app, resources={
        r"/api/*": {
            "origins": [
                "http://localhost:5173",
                "http://127.0.0.1:5173",
            ],
            "supports_credentials": True,
        }
    })

    # ── Register all route blueprints ──
    register_routes(app)

    # ── Create database tables if they don't exist ──
    with app.app_context():
        db.create_all()

    # ── Health check endpoint ──
    @app.route("/api/health")
    def health():
        return {"status": "ok", "message": "PhishBuster API is running!"}

    return app


# ──────────────────────────────────────────────
# RUN THE SERVER
# ──────────────────────────────────────────────

if __name__ == "__main__":
    app = create_app()
    print("\n🛡️  PhishBuster API is running!")
    print("   Backend:  http://127.0.0.1:5000")
    print("   Health:   http://127.0.0.1:5000/api/health\n")
    app.run(debug=True, port=5000)
