"""
routes/history.py - Scan History Routes
========================================
Lets logged-in users view and delete their past scans.

Endpoints:
  GET    /api/history      - Get paginated scan history
  DELETE /api/history/<id> - Delete a single scan record
"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from extensions import db
from models import ScanHistory

history_bp = Blueprint("history", __name__)


@history_bp.route("", methods=["GET"])
@jwt_required()
def get_history():
    """
    Get the current user's scan history (newest first).
    Query params: ?page=1&per_page=10
    """
    user_id = int(get_jwt_identity())
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 10, type=int)

    # Paginated query, newest scans first
    pagination = (
        ScanHistory.query
        .filter_by(user_id=user_id)
        .order_by(ScanHistory.created_at.desc())
        .paginate(page=page, per_page=per_page, error_out=False)
    )

    return jsonify({
        "scans": [scan.to_dict() for scan in pagination.items],
        "total": pagination.total,
        "page": pagination.page,
        "pages": pagination.pages,
    })


@history_bp.route("/<int:scan_id>", methods=["DELETE"])
@jwt_required()
def delete_scan(scan_id):
    """Delete a single scan record (must belong to current user)."""
    user_id = int(get_jwt_identity())

    scan = ScanHistory.query.get(scan_id)

    if not scan:
        return jsonify({"error": "Scan not found"}), 404

    # Make sure the scan belongs to this user
    if scan.user_id != user_id:
        return jsonify({"error": "Not authorized to delete this scan"}), 403

    db.session.delete(scan)
    db.session.commit()

    return jsonify({"message": "Scan deleted successfully"})
