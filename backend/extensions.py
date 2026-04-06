"""
extensions.py - Flask Extension Instances
=========================================
We create extension instances here (without an app) so that
multiple modules can import them without circular imports.
They get initialized with the app in app.py's create_app().
"""

from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_bcrypt import Bcrypt

# Database ORM
db = SQLAlchemy()

# JWT authentication
jwt = JWTManager()

# Password hashing
bcrypt = Bcrypt()
