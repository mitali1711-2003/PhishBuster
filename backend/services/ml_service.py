"""
ml_service.py - Machine Learning Service
==========================================
Loads the trained models once at startup and provides
prediction functions for the rest of the app.

This keeps ML logic separate from Flask route handlers.
"""

import joblib
import numpy as np
import pandas as pd
from config import Config
from utils import extract_url_features, URL_FEATURE_NAMES


# ──────────────────────────────────────────────
# LOAD MODELS (happens once when this module is imported)
# ──────────────────────────────────────────────

url_model = joblib.load(Config.URL_MODEL_PATH)
email_model = joblib.load(Config.EMAIL_MODEL_PATH)
tfidf_vectorizer = joblib.load(Config.TFIDF_PATH)


def predict_url(url: str) -> dict:
    """
    Analyze a URL and return prediction results.

    Returns:
        {
            "prediction": 0 or 1,
            "confidence": float (0-100),
            "risk_score": float (0-100),
            "probabilities": [safe_prob, phishing_prob],
            "features": [list of 9 extracted features]
        }
    """
    # Extract the 9 numeric features from the URL
    features = extract_url_features(url)
    features_df = pd.DataFrame([features], columns=URL_FEATURE_NAMES)

    # Get prediction (0=safe, 1=phishing) and probabilities
    prediction = int(url_model.predict(features_df)[0])
    probabilities = url_model.predict_proba(features_df)[0]

    return {
        "prediction": prediction,
        "confidence": round(float(max(probabilities)) * 100, 1),
        "risk_score": round(float(probabilities[1]) * 100, 1),
        "probabilities": probabilities.tolist(),
        "features": features,
        "feature_importances": url_model.feature_importances_,
    }


def predict_email(text: str) -> dict:
    """
    Analyze email/message text and return prediction results.

    Returns:
        {
            "prediction": 0 or 1,
            "confidence": float (0-100),
            "risk_score": float (0-100),
            "probabilities": [safe_prob, phishing_prob],
        }
    """
    from utils import preprocess_text

    # Clean the text and convert to TF-IDF vector
    clean = preprocess_text(text)
    text_vector = tfidf_vectorizer.transform([clean])

    # Get prediction and probabilities
    prediction = int(email_model.predict(text_vector)[0])
    probabilities = email_model.predict_proba(text_vector)[0]

    return {
        "prediction": prediction,
        "confidence": round(float(max(probabilities)) * 100, 1),
        "risk_score": round(float(probabilities[1]) * 100, 1),
        "probabilities": probabilities.tolist(),
        "model_coefs": email_model.coef_,
    }
