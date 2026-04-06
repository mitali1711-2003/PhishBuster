"""
config.py - Application Configuration
======================================
All settings for the Flask app are stored here.
Change SECRET_KEY to something random in production!
"""

import os
from datetime import timedelta

# Base directory = backend/ folder
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
# Project root = one level up from backend/
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, ".."))


class Config:
    """Flask configuration class."""

    # Secret key for signing JWTs and session cookies
    # In production, set this as an environment variable!
    SECRET_KEY = os.environ.get("SECRET_KEY", "phishbuster-dev-secret-key-change-me")

    # SQLite database file (stored inside backend/)
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(BASE_DIR, 'phishbuster.db')}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # JWT settings
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY", SECRET_KEY)
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=24)

    # Paths to trained ML model files
    MODEL_DIR = os.path.join(PROJECT_ROOT, "model")
    URL_MODEL_PATH = os.path.join(MODEL_DIR, "url_model.pkl")
    EMAIL_MODEL_PATH = os.path.join(MODEL_DIR, "email_model.pkl")
    TFIDF_PATH = os.path.join(MODEL_DIR, "tfidf_vectorizer.pkl")
