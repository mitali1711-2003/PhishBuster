"""
generate_dataset.py - Create sample datasets for training
==========================================================
Run from inside the backend/ folder:
    cd backend
    python generate_dataset.py
"""

import os
import random
import pandas as pd
from config import PROJECT_ROOT

random.seed(42)

DATASET_DIR = os.path.join(PROJECT_ROOT, "dataset")
os.makedirs(DATASET_DIR, exist_ok=True)


def generate_url_dataset(n_samples=2000):
    safe_domains = [
        "google.com", "github.com", "wikipedia.org",
        "stackoverflow.com", "python.org", "microsoft.com",
        "apple.com", "amazon.com", "linkedin.com", "medium.com",
        "youtube.com", "twitter.com", "facebook.com",
        "reddit.com", "netflix.com", "spotify.com",
    ]
    phishing_patterns = [
        "secure-login-{}.com", "account-verify-{}.net",
        "update-{}-info.com", "free-{}-prize.org",
        "urgent-{}-alert.com", "{}-security-check.net",
        "confirm-{}-now.com", "login-{}-verify.org",
        "{}-password-reset.com", "claim-{}-reward.net",
    ]
    words = [
        "bank", "paypal", "amazon", "apple", "google",
        "microsoft", "netflix", "facebook", "instagram", "wallet",
    ]
    safe_paths = [
        "/about", "/contact", "/help", "/docs", "/blog",
        "/products", "/services", "/search?q=python",
        "/articles/tech", "/user/profile",
    ]
    phishing_paths = [
        "/login?token=abc123&redirect=true",
        "/verify?user=admin@mail.com",
        "/secure/update?id=99999",
        "/account/confirm?session=xyz",
        "/reset?email=victim@test.com&code=1234",
    ]

    rows = []
    half = n_samples // 2

    for _ in range(half):
        domain = random.choice(safe_domains)
        path = random.choice(safe_paths) if random.random() > 0.3 else ""
        scheme = "https" if random.random() > 0.1 else "http"
        rows.append({"url": f"{scheme}://{domain}{path}", "label": 0})

    for _ in range(half):
        pattern = random.choice(phishing_patterns)
        word = random.choice(words)
        domain = pattern.format(word)
        if random.random() > 0.5:
            domain = f"{random.choice(words)}.{domain}"
        path = random.choice(phishing_paths) if random.random() > 0.3 else ""
        scheme = "http" if random.random() > 0.3 else "https"
        if random.random() > 0.8:
            domain = f"{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}"
        rows.append({"url": f"{scheme}://{domain}{path}", "label": 1})

    random.shuffle(rows)
    return pd.DataFrame(rows)


def generate_email_dataset(n_samples=2000):
    safe_messages = [
        "Hi team, please find the meeting notes attached. Let me know if you have questions.",
        "Your order has been shipped and will arrive by Friday. Thank you for shopping with us.",
        "Reminder: Project deadline is next Monday. Please submit your reports.",
        "Welcome to our newsletter! Here are this week's top articles.",
        "Your subscription has been renewed successfully. No action needed.",
        "The quarterly report is ready for review. Access it on the shared drive.",
        "Thanks for attending the webinar. Here is the recording link.",
        "Please review the pull request when you get a chance.",
        "Happy birthday! Wishing you a wonderful day ahead.",
        "The office will be closed on Friday for maintenance.",
        "Here are the lecture notes from today's class.",
        "Your library book is due next week. Please return or renew.",
        "Team lunch is scheduled for Thursday at noon in the cafeteria.",
        "The new software update includes bug fixes and performance improvements.",
        "Congratulations on completing the course! Your certificate is attached.",
    ]
    phishing_messages = [
        "URGENT: Your account has been compromised! Click here immediately to verify your identity and secure your account.",
        "You have won a $1,000 gift card! Claim your prize now by clicking the link below. Offer expires in 24 hours!",
        "Your bank account will be suspended unless you verify your information within 24 hours. Click here to update.",
        "ALERT: Unusual login detected on your account. Verify your password immediately to prevent unauthorized access.",
        "Congratulations! You've been selected for an exclusive reward. Enter your credit card details to claim your prize.",
        "Your Netflix account payment failed. Update your billing information now to avoid service interruption.",
        "IRS Notice: You are eligible for a tax refund of $3,500. Submit your SSN and bank details to receive payment.",
        "WARNING: Your computer is infected with a virus! Download our security tool immediately to protect your data.",
        "Dear customer, we detected suspicious activity. Confirm your identity by providing your password and security code.",
        "Act now! Limited time offer - transfer $100 and receive $10,000 back. This is a guaranteed investment opportunity.",
        "Your Apple ID has been locked for security reasons. Click here to unlock your account immediately.",
        "FINAL WARNING: Your email storage is full. Click here to upgrade or your emails will be deleted permanently.",
        "You have an unclaimed package. Pay the $2.99 delivery fee now to receive your parcel.",
        "Your social security number has been compromised. Call this number immediately to protect your identity.",
        "Exclusive job offer: Work from home and earn $5000 per week! No experience needed. Reply with your personal details.",
    ]

    rows = []
    half = n_samples // 2

    for _ in range(half):
        msg = random.choice(safe_messages)
        if random.random() > 0.5:
            msg += " " + random.choice(["Best regards.", "Thanks!", "Cheers.", "Kind regards.", "See you soon."])
        rows.append({"text": msg, "label": 0})

    for _ in range(half):
        msg = random.choice(phishing_messages)
        if random.random() > 0.5:
            msg += " " + random.choice(["Act now!", "Don't delay!", "This is your last chance!", "Verify immediately!"])
        rows.append({"text": msg, "label": 1})

    random.shuffle(rows)
    return pd.DataFrame(rows)


if __name__ == "__main__":
    print("Generating URL dataset...")
    url_df = generate_url_dataset(2000)
    url_df.to_csv(os.path.join(DATASET_DIR, "url_dataset.csv"), index=False)
    print(f"  Saved {len(url_df)} rows")

    print("Generating Email dataset...")
    email_df = generate_email_dataset(2000)
    email_df.to_csv(os.path.join(DATASET_DIR, "email_dataset.csv"), index=False)
    print(f"  Saved {len(email_df)} rows")

    print("\nDone! Run: python train_models.py")
