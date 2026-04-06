"""
models.py - Database Models
============================
Defines all database tables using SQLAlchemy ORM.
Each class = one table in the SQLite database.
"""

from datetime import datetime, timezone
from extensions import db


class User(db.Model):
    """Registered user who can log in and track scan history."""
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)  # bcrypt hash
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    # Relationship: one user has many scans
    scans = db.relationship("ScanHistory", backref="user", lazy=True)
    quiz_attempts = db.relationship("QuizAttempt", backref="user", lazy=True)

    def to_dict(self):
        """Convert to JSON-safe dictionary (no password!)."""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "created_at": self.created_at.isoformat(),
        }


class ScanHistory(db.Model):
    """Record of every URL/email scan performed by a logged-in user."""
    __tablename__ = "scan_history"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    scan_type = db.Column(db.String(10), nullable=False)   # "url" or "email"
    input_text = db.Column(db.Text, nullable=False)         # the URL or email text
    result = db.Column(db.String(10), nullable=False)       # "safe" or "phishing"
    confidence = db.Column(db.Float, nullable=False)
    risk_score = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            "id": self.id,
            "scan_type": self.scan_type,
            "input_text": self.input_text,
            "result": self.result,
            "confidence": self.confidence,
            "risk_score": self.risk_score,
            "created_at": self.created_at.isoformat(),
        }


class QuizQuestion(db.Model):
    """A phishing awareness quiz question with 4 options."""
    __tablename__ = "quiz_questions"

    id = db.Column(db.Integer, primary_key=True)
    question = db.Column(db.Text, nullable=False)
    option_a = db.Column(db.String(300), nullable=False)
    option_b = db.Column(db.String(300), nullable=False)
    option_c = db.Column(db.String(300), nullable=False)
    option_d = db.Column(db.String(300), nullable=False)
    correct_option = db.Column(db.String(1), nullable=False)  # "a", "b", "c", or "d"
    explanation = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), default="general")    # "url", "email", "social_engineering"

    def to_dict(self, include_answer=False):
        """Convert to dictionary. Only include answer when checking results."""
        data = {
            "id": self.id,
            "question": self.question,
            "options": {
                "a": self.option_a,
                "b": self.option_b,
                "c": self.option_c,
                "d": self.option_d,
            },
            "category": self.category,
        }
        if include_answer:
            data["correct_option"] = self.correct_option
            data["explanation"] = self.explanation
        return data


class QuizAttempt(db.Model):
    """Record of a user's quiz attempt and score."""
    __tablename__ = "quiz_attempts"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    score = db.Column(db.Integer, nullable=False)
    total = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            "id": self.id,
            "score": self.score,
            "total": self.total,
            "percentage": round((self.score / self.total) * 100, 1) if self.total > 0 else 0,
            "created_at": self.created_at.isoformat(),
        }
