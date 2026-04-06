"""
train_models.py - Train and save the ML models
================================================
Run from inside the backend/ folder:
    cd backend
    python train_models.py
"""

import os
import sys

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, classification_report
import joblib

from utils import extract_url_features, preprocess_text
from config import PROJECT_ROOT

# Paths relative to project root
DATASET_DIR = os.path.join(PROJECT_ROOT, "dataset")
MODEL_DIR = os.path.join(PROJECT_ROOT, "model")

# Ensure model directory exists
os.makedirs(MODEL_DIR, exist_ok=True)

# ══════════════════════════════════════════════
# PART 1: URL PHISHING MODEL  (Random Forest)
# ══════════════════════════════════════════════

print("=" * 50)
print("TRAINING URL PHISHING MODEL")
print("=" * 50)

url_df = pd.read_csv(os.path.join(DATASET_DIR, "url_dataset.csv"))
print(f"\nLoaded {len(url_df)} URL samples")

print("Extracting features from URLs...")
feature_names = [
    "url_length", "has_https", "has_at_symbol", "has_dash",
    "num_subdomains", "num_digits", "num_special_chars",
    "path_length", "has_ip_address",
]
features = url_df["url"].apply(extract_url_features).tolist()
X_url = pd.DataFrame(features, columns=feature_names)
y_url = url_df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X_url, y_url, test_size=0.2, random_state=42
)

url_model = RandomForestClassifier(n_estimators=100, random_state=42)
url_model.fit(X_train, y_train)

y_pred = url_model.predict(X_test)
print(f"\nURL Model Accuracy: {accuracy_score(y_test, y_pred) * 100:.1f}%")
print(classification_report(y_test, y_pred, target_names=["Safe", "Phishing"]))

joblib.dump(url_model, os.path.join(MODEL_DIR, "url_model.pkl"))
print("Model saved -> model/url_model.pkl")

# ══════════════════════════════════════════════
# PART 2: EMAIL PHISHING MODEL  (Logistic Regression + TF-IDF)
# ══════════════════════════════════════════════

print("\n" + "=" * 50)
print("TRAINING EMAIL PHISHING MODEL")
print("=" * 50)

email_df = pd.read_csv(os.path.join(DATASET_DIR, "email_dataset.csv"))
print(f"\nLoaded {len(email_df)} email samples")

email_df["clean_text"] = email_df["text"].apply(preprocess_text)

tfidf = TfidfVectorizer(max_features=5000)
X_email = tfidf.fit_transform(email_df["clean_text"])
y_email = email_df["label"]

X_train_e, X_test_e, y_train_e, y_test_e = train_test_split(
    X_email, y_email, test_size=0.2, random_state=42
)

email_model = LogisticRegression(max_iter=1000, random_state=42)
email_model.fit(X_train_e, y_train_e)

y_pred_e = email_model.predict(X_test_e)
print(f"\nEmail Model Accuracy: {accuracy_score(y_test_e, y_pred_e) * 100:.1f}%")
print(classification_report(y_test_e, y_pred_e, target_names=["Safe", "Phishing"]))

joblib.dump(email_model, os.path.join(MODEL_DIR, "email_model.pkl"))
joblib.dump(tfidf, os.path.join(MODEL_DIR, "tfidf_vectorizer.pkl"))

print("\n" + "=" * 50)
print("ALL MODELS TRAINED SUCCESSFULLY!")
print("=" * 50)
