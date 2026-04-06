"""
routes/predict.py - Prediction Routes
=======================================
Handles URL and email phishing predictions.
If the user is logged in, saves the scan to history.

Endpoints:
  POST /api/predict/url    - Analyze a URL
  POST /api/predict/email  - Analyze email text
"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from extensions import db
from models import ScanHistory
from services.ml_service import predict_url, predict_email
from services.xai_service import get_url_explanation, get_email_explanation

predict_bp = Blueprint("predict", __name__)


@predict_bp.route("/url", methods=["POST"])
@jwt_required(optional=True)  # Works with or without login
def scan_url():
    """
    Analyze a URL for phishing indicators.
    Request: {"url": "https://suspicious-site.com"}
    """
    data = request.get_json()
    url = data.get("url", "").strip()

    if not url:
        return jsonify({"error": "No URL provided"}), 400

    # Run ML prediction
    result = predict_url(url)

    # Generate XAI explanation
    explanation = get_url_explanation(
        result["features"],
        result["feature_importances"],
        result["prediction"],
    )

    # If user is logged in, save to scan history
    user_id = get_jwt_identity()
    if user_id:
        scan = ScanHistory(
            user_id=int(user_id),
            scan_type="url",
            input_text=url,
            result="phishing" if result["prediction"] == 1 else "safe",
            confidence=result["confidence"],
            risk_score=result["risk_score"],
        )
        db.session.add(scan)
        db.session.commit()

    return jsonify({
        "result": "phishing" if result["prediction"] == 1 else "safe",
        "confidence": result["confidence"],
        "risk_score": result["risk_score"],
        "explanation": explanation,
    })


@predict_bp.route("/email", methods=["POST"])
@jwt_required(optional=True)
def scan_email():
    """
    Analyze email/message text for phishing language.
    Request: {"text": "URGENT: Click here to verify your account!"}
    """
    data = request.get_json()
    text = data.get("text", "").strip()

    if not text:
        return jsonify({"error": "No text provided"}), 400

    # Run ML prediction
    result = predict_email(text)

    # Generate XAI explanation
    explanation = get_email_explanation(
        text,
        result["model_coefs"],
        result["prediction"],
    )

    # If user is logged in, save to scan history
    user_id = get_jwt_identity()
    if user_id:
        scan = ScanHistory(
            user_id=int(user_id),
            scan_type="email",
            input_text=text[:500],  # Truncate long emails
            result="phishing" if result["prediction"] == 1 else "safe",
            confidence=result["confidence"],
            risk_score=result["risk_score"],
        )
        db.session.add(scan)
        db.session.commit()

    return jsonify({
        "result": "phishing" if result["prediction"] == 1 else "safe",
        "confidence": result["confidence"],
        "risk_score": result["risk_score"],
        "explanation": explanation,
    })
