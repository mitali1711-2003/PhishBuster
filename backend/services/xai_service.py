"""
xai_service.py - Explainable AI Service
=========================================
Generates human-readable explanations for model predictions.
Wraps the explain functions from utils.py and formats the
response for the API.
"""

from utils import explain_url_prediction, explain_email_prediction
from services.ml_service import tfidf_vectorizer


def get_url_explanation(features: list, feature_importances, prediction: int) -> dict:
    """
    Build a full explanation dict for a URL prediction.

    Returns:
        {
            "summary": "Human-readable sentence",
            "features": [...],      # all 9 features with impact scores
            "suspicious": [...],    # only flagged features
        }
    """
    explanations = explain_url_prediction(features, feature_importances)
    suspicious_flags = [e for e in explanations if e["suspicious"]]

    # Build a summary sentence
    if prediction == 1 and suspicious_flags:
        reasons = [e["reason"] for e in suspicious_flags[:4]]
        summary = "This URL looks like phishing because it " + "; ".join(reasons) + "."
    elif prediction == 1:
        summary = "This URL has patterns commonly found in phishing sites."
    else:
        summary = "This URL does not show significant phishing indicators."

    return {
        "summary": summary,
        "features": explanations,
        "suspicious": suspicious_flags,
    }


def get_email_explanation(text: str, model_coefs, prediction: int) -> dict:
    """
    Build a full explanation dict for an email prediction.

    Returns:
        {
            "summary": "Human-readable sentence",
            "suspicious_words": [...],  # top phishing signal words
            "safe_words": [...],        # top safety signal words
        }
    """
    word_scores = explain_email_prediction(text, tfidf_vectorizer, model_coefs)

    suspicious_words = [w for w in word_scores if w["suspicious"]][:8]
    safe_words = [w for w in word_scores if not w["suspicious"]][:4]

    # Build a summary sentence
    if prediction == 1 and suspicious_words:
        top_words = [w["word"] for w in suspicious_words[:5]]
        summary = (
            "This message looks like phishing because it contains "
            "suspicious keywords: " + ", ".join(f'"{w}"' for w in top_words) + "."
        )
    elif prediction == 1:
        summary = "This message has language patterns commonly found in phishing emails."
    else:
        summary = "This message does not show significant phishing language patterns."

    return {
        "summary": summary,
        "suspicious_words": suspicious_words,
        "safe_words": safe_words,
    }
