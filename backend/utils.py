"""
utils.py - Helper functions for phishing detection
===================================================
This file contains all the feature extraction logic.
- extract_url_features(): pulls numeric features from a URL
- preprocess_text(): cleans email/message text for NLP
"""

import re
from urllib.parse import urlparse


# ──────────────────────────────────────────────
# URL FEATURE EXTRACTION
# ──────────────────────────────────────────────

def extract_url_features(url: str) -> list[float]:
    """
    Given a URL string, return a list of 9 numeric features
    that our Random Forest model was trained on.

    Features (in order):
      0  url_length          – total characters in the URL
      1  has_https           – 1 if scheme is https, else 0
      2  has_at_symbol       – 1 if '@' is present (often phishing)
      3  has_dash            – 1 if '-' is in the domain
      4  num_subdomains      – number of dots in the hostname
      5  num_digits          – count of digit characters
      6  num_special_chars   – count of special characters like ?,=,&,#,%
      7  path_length         – length of the URL path
      8  has_ip_address      – 1 if the hostname looks like an IP address
    """
    try:
        parsed = urlparse(url)

        # If user typed "example.com" without scheme, fix it
        if not parsed.scheme:
            parsed = urlparse("http://" + url)

        hostname = parsed.hostname or ""
        path = parsed.path or ""

        url_length = len(url)
        has_https = 1 if parsed.scheme == "https" else 0
        has_at_symbol = 1 if "@" in url else 0
        has_dash = 1 if "-" in hostname else 0
        num_subdomains = hostname.count(".")
        num_digits = sum(c.isdigit() for c in url)
        num_special_chars = sum(url.count(ch) for ch in ["?", "=", "&", "#", "%"])
        path_length = len(path)

        # Check if the hostname is an IP address (e.g. 192.168.1.1)
        ip_pattern = re.compile(
            r"^(\d{1,3}\.){3}\d{1,3}$"
        )
        has_ip_address = 1 if ip_pattern.match(hostname) else 0

        return [
            url_length,
            has_https,
            has_at_symbol,
            has_dash,
            num_subdomains,
            num_digits,
            num_special_chars,
            path_length,
            has_ip_address,
        ]

    except Exception:
        # If parsing fails, return zeros (safe fallback)
        return [0.0] * 9


# Human-readable names and descriptions for each URL feature.
# Used by the XAI (Explainable AI) module to tell the user
# WHY a URL was flagged as phishing.

URL_FEATURE_NAMES = [
    "url_length",
    "has_https",
    "has_at_symbol",
    "has_dash",
    "num_subdomains",
    "num_digits",
    "num_special_chars",
    "path_length",
    "has_ip_address",
]

# For each feature, we store:
#   - a short human-readable label
#   - what a "suspicious" value looks like (so we can explain it)
URL_FEATURE_DESCRIPTIONS = {
    "url_length":       ("URL length", "unusually long URL ({val} characters)"),
    "has_https":        ("HTTPS", "does not use secure HTTPS connection"),
    "has_at_symbol":    ("'@' symbol", "contains '@' symbol often used to disguise the real domain"),
    "has_dash":         ("Dashes in domain", "domain contains dashes, a common phishing tactic"),
    "num_subdomains":   ("Subdomains", "has {val} subdomain levels (legitimate sites usually have 1-2)"),
    "num_digits":       ("Digits in URL", "contains {val} digits which can indicate a generated URL"),
    "num_special_chars": ("Special characters", "contains {val} special characters (?, =, &, #, %)"),
    "path_length":      ("Path length", "has a long path ({val} characters) which may hide the real destination"),
    "has_ip_address":   ("IP address", "uses a raw IP address instead of a domain name"),
}


def explain_url_prediction(features: list[float], feature_importances) -> list[dict]:
    """
    Given the 9 extracted URL features and the model's feature_importances_,
    return a list of human-readable explanations sorted by importance.

    Each item: {"feature": "...", "reason": "...", "impact": 0.0-1.0, "suspicious": bool}

    HOW IT WORKS (beginner explanation):
    ─────────────────────────────────────
    Random Forest tells us how important each feature was for making
    decisions (feature_importances_). We combine that with the actual
    feature values to decide which ones look suspicious and build
    plain-English explanations.
    """
    explanations = []

    for i, name in enumerate(URL_FEATURE_NAMES):
        value = features[i]
        importance = float(feature_importances[i])
        label, reason_template = URL_FEATURE_DESCRIPTIONS[name]

        # Decide if this specific feature value looks suspicious
        suspicious = False
        if name == "url_length" and value > 54:
            suspicious = True
        elif name == "has_https" and value == 0:
            suspicious = True
        elif name == "has_at_symbol" and value == 1:
            suspicious = True
        elif name == "has_dash" and value == 1:
            suspicious = True
        elif name == "num_subdomains" and value > 2:
            suspicious = True
        elif name == "num_digits" and value > 5:
            suspicious = True
        elif name == "num_special_chars" and value > 2:
            suspicious = True
        elif name == "path_length" and value > 20:
            suspicious = True
        elif name == "has_ip_address" and value == 1:
            suspicious = True

        reason = reason_template.format(val=int(value))

        explanations.append({
            "feature": label,
            "reason": reason,
            "impact": round(importance, 3),
            "value": value,
            "suspicious": suspicious,
        })

    # Sort by importance (highest first)
    explanations.sort(key=lambda x: x["impact"], reverse=True)
    return explanations


def explain_email_prediction(text: str, tfidf_vectorizer, model_coefs) -> list[dict]:
    """
    Given the original email text, the fitted TF-IDF vectorizer, and
    the Logistic Regression coefficients, return the most suspicious
    keywords and why they matter.

    HOW IT WORKS (beginner explanation):
    ─────────────────────────────────────
    Logistic Regression assigns a weight (coefficient) to every word
    in its vocabulary:
      - Positive weight → word is associated with PHISHING
      - Negative weight → word is associated with SAFE emails

    We look at which words from the user's text have the highest
    positive weights — those are the "suspicious keywords".
    """
    # Get the vocabulary: word → index mapping
    vocab = tfidf_vectorizer.vocabulary_

    # model_coefs is a 1D array: one weight per word in vocabulary
    # Positive = phishing signal, Negative = safe signal
    coefs = model_coefs.ravel()

    # Clean the text the same way we do before prediction
    clean = preprocess_text(text)
    words_in_text = clean.split()

    # For each word in the user's text, find its phishing weight
    word_scores = []
    seen = set()  # avoid duplicates
    for word in words_in_text:
        if word in seen:
            continue
        seen.add(word)
        if word in vocab:
            idx = vocab[word]
            score = float(coefs[idx])
            word_scores.append({
                "word": word,
                "score": round(score, 3),
                "suspicious": score > 0,  # positive = phishing signal
            })

    # Sort: most suspicious words first
    word_scores.sort(key=lambda x: x["score"], reverse=True)

    return word_scores


# ──────────────────────────────────────────────
# TEXT PREPROCESSING (for emails / messages)
# ──────────────────────────────────────────────

def preprocess_text(text: str) -> str:
    """
    Clean and normalize text for the email phishing model.

    Steps:
      1. Lowercase everything
      2. Remove non-alphabetic characters
      3. Tokenize into words
      4. Remove common English stopwords (the, is, a …)
      5. Rejoin into a single string
    """
    # Step 1 – lowercase
    text = text.lower()

    # Step 2 – keep only letters and spaces
    text = re.sub(r"[^a-z\s]", "", text)

    # Step 3 – split into individual words
    words = text.split()

    # Step 4 – remove stopwords (common English words that don't carry meaning)
    stop_words = {
        "i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you",
        "your", "yours", "yourself", "yourselves", "he", "him", "his",
        "himself", "she", "her", "hers", "herself", "it", "its", "itself",
        "they", "them", "their", "theirs", "themselves", "what", "which",
        "who", "whom", "this", "that", "these", "those", "am", "is", "are",
        "was", "were", "be", "been", "being", "have", "has", "had", "having",
        "do", "does", "did", "doing", "a", "an", "the", "and", "but", "if",
        "or", "because", "as", "until", "while", "of", "at", "by", "for",
        "with", "about", "against", "between", "through", "during", "before",
        "after", "above", "below", "to", "from", "up", "down", "in", "out",
        "on", "off", "over", "under", "again", "further", "then", "once",
        "here", "there", "when", "where", "why", "how", "all", "both",
        "each", "few", "more", "most", "other", "some", "such", "no", "nor",
        "not", "only", "own", "same", "so", "than", "too", "very", "s", "t",
        "can", "will", "just", "don", "should", "now",
    }
    words = [w for w in words if w not in stop_words]

    # Step 5 – join back
    return " ".join(words)
