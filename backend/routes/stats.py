"""
routes/stats.py - Statistics Routes
=====================================
Returns scan statistics for the dashboard.

Endpoints:
  GET /api/stats - Get global + per-user stats
"""

from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from models import ScanHistory

stats_bp = Blueprint("stats", __name__)


@stats_bp.route("", methods=["GET"])
@jwt_required(optional=True)
def get_stats():
    """
    Get scan statistics.
    Returns global stats, plus user-specific stats if logged in.
    """
    # Global stats (all users combined)
    total_scans = ScanHistory.query.count()
    phishing_detected = ScanHistory.query.filter_by(result="phishing").count()
    safe_count = total_scans - phishing_detected

    response = {
        "total_scans": total_scans,
        "phishing_detected": phishing_detected,
        "safe_count": safe_count,
    }

    # If user is logged in, add their personal stats
    user_id = get_jwt_identity()
    if user_id:
        user_id = int(user_id)
        user_total = ScanHistory.query.filter_by(user_id=user_id).count()
        user_phishing = ScanHistory.query.filter_by(
            user_id=user_id, result="phishing"
        ).count()
        response["user_scans"] = {
            "total": user_total,
            "phishing": user_phishing,
            "safe": user_total - user_phishing,
        }

    return jsonify(response)
