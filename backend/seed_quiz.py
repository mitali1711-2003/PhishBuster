"""
seed_quiz.py - Populate Quiz Questions
========================================
Run this once to add phishing awareness quiz questions
to the database.

Usage:
    cd backend
    python seed_quiz.py
"""

from app import create_app
from extensions import db
from models import QuizQuestion

# 25 phishing awareness questions covering URL, email, and social engineering
QUESTIONS = [
    {
        "question": "Which of the following URLs is most likely a phishing attempt?",
        "option_a": "https://www.google.com/search?q=weather",
        "option_b": "http://secure-google-login.verify-account.com",
        "option_c": "https://docs.google.com/document/d/abc123",
        "option_d": "https://mail.google.com/inbox",
        "correct_option": "b",
        "explanation": "The URL 'secure-google-login.verify-account.com' is suspicious because the actual domain is 'verify-account.com', not Google. Phishers use brand names in subdomains to trick users.",
        "category": "url",
    },
    {
        "question": "What does HTTPS in a URL indicate?",
        "option_a": "The website is 100% safe and trustworthy",
        "option_b": "The connection between you and the server is encrypted",
        "option_c": "The website has been verified by the government",
        "option_d": "The website cannot contain malware",
        "correct_option": "b",
        "explanation": "HTTPS means the data transmitted is encrypted, but phishing sites can also use HTTPS. Always check the full domain name, not just the lock icon.",
        "category": "url",
    },
    {
        "question": "You receive an email: 'Your Netflix account will be suspended in 24 hours! Click here to update payment.' What should you do?",
        "option_a": "Click the link and update your payment immediately",
        "option_b": "Reply to the email asking for more details",
        "option_c": "Go directly to netflix.com by typing it in your browser",
        "option_d": "Forward the email to all your friends as a warning",
        "correct_option": "c",
        "explanation": "Never click links in urgent emails. Instead, go directly to the official website by typing the URL yourself. This way, you avoid any phishing links.",
        "category": "email",
    },
    {
        "question": "Which is a common sign of a phishing email?",
        "option_a": "Sent from a company's official domain",
        "option_b": "Contains a personalized greeting with your name",
        "option_c": "Creates urgency like 'Act immediately or lose access'",
        "option_d": "Includes an unsubscribe link at the bottom",
        "correct_option": "c",
        "explanation": "Phishing emails create a false sense of urgency to pressure you into acting without thinking. Phrases like 'Act now', 'Immediately', 'Within 24 hours' are red flags.",
        "category": "email",
    },
    {
        "question": "What is 'spear phishing'?",
        "option_a": "Phishing that targets a specific person or organization",
        "option_b": "Phishing done through phone calls",
        "option_c": "Phishing that uses pop-up ads",
        "option_d": "Phishing that only targets bank accounts",
        "correct_option": "a",
        "explanation": "Spear phishing is a targeted attack where the attacker researches the victim and crafts a personalized message, making it much harder to detect than generic phishing.",
        "category": "social_engineering",
    },
    {
        "question": "An email from your 'bank' asks you to verify your account by sending your password. What does this indicate?",
        "option_a": "Normal security procedure",
        "option_b": "Definitely a phishing attempt",
        "option_c": "Only safe if the email looks official",
        "option_d": "Safe if it comes from the bank's email domain",
        "correct_option": "b",
        "explanation": "No legitimate bank or company will ever ask for your password via email. This is always a phishing attempt, regardless of how official the email looks.",
        "category": "email",
    },
    {
        "question": "Which URL feature is suspicious?",
        "option_a": "The URL contains a path like /products/shoes",
        "option_b": "The domain uses an IP address like http://192.168.1.1/login",
        "option_c": "The URL starts with https://",
        "option_d": "The URL is short and simple",
        "correct_option": "b",
        "explanation": "Legitimate websites use domain names, not raw IP addresses. Phishers use IP addresses to hide the true identity of their fake websites.",
        "category": "url",
    },
    {
        "question": "What is 'vishing'?",
        "option_a": "Phishing through video calls",
        "option_b": "Phishing through voice/phone calls",
        "option_c": "Phishing through virtual reality",
        "option_d": "Phishing through video games",
        "correct_option": "b",
        "explanation": "Vishing (voice phishing) is when attackers call you pretending to be from a bank, tech support, or government agency to steal your personal information.",
        "category": "social_engineering",
    },
    {
        "question": "You see a URL: https://www.arnazon.com/deals. What's suspicious?",
        "option_a": "It uses HTTPS",
        "option_b": "It has /deals in the path",
        "option_c": "The domain 'arnazon' is a misspelling of 'amazon'",
        "option_d": "Nothing is suspicious",
        "correct_option": "c",
        "explanation": "This is called typosquatting — using a domain that looks similar to a real one. 'arnazon' looks like 'amazon' but with 'rn' instead of 'm'. Always check domain names carefully!",
        "category": "url",
    },
    {
        "question": "What should you check first when you receive a suspicious email?",
        "option_a": "The email design and formatting",
        "option_b": "The sender's actual email address",
        "option_c": "Whether it has attachments",
        "option_d": "The time it was sent",
        "correct_option": "b",
        "explanation": "Always check the sender's full email address. Phishers often use addresses like 'support@paypa1.com' (number 1 instead of letter l) or random domains that look official.",
        "category": "email",
    },
    {
        "question": "What is a 'man-in-the-middle' attack?",
        "option_a": "An attacker physically stands between two people",
        "option_b": "An attacker intercepts communication between two parties",
        "option_c": "An attacker sends emails from a middle manager's account",
        "option_d": "An attacker hacks the middleman in a supply chain",
        "correct_option": "b",
        "explanation": "In a man-in-the-middle attack, the attacker secretly intercepts and possibly alters communication between two parties who believe they are communicating directly with each other.",
        "category": "social_engineering",
    },
    {
        "question": "Which is the safest way to handle a suspicious email attachment?",
        "option_a": "Open it to check what's inside",
        "option_b": "Download it but don't open it",
        "option_c": "Delete the email without opening the attachment",
        "option_d": "Forward it to your IT department for analysis",
        "correct_option": "d",
        "explanation": "Never open suspicious attachments — they can contain malware. Forward the email to your IT department or report it as phishing. They have tools to safely analyze it.",
        "category": "email",
    },
    {
        "question": "A URL contains '@' symbol like http://google.com@malicious-site.com. Where does it actually go?",
        "option_a": "google.com",
        "option_b": "malicious-site.com",
        "option_c": "Both sites simultaneously",
        "option_d": "Neither site",
        "correct_option": "b",
        "explanation": "The '@' symbol in a URL makes everything before it the username, not the domain. The real destination is malicious-site.com. This is a classic phishing trick!",
        "category": "url",
    },
    {
        "question": "What is 'smishing'?",
        "option_a": "Phishing through smoke signals",
        "option_b": "Phishing through SMS text messages",
        "option_c": "Phishing through smart home devices",
        "option_d": "Phishing through social media posts",
        "correct_option": "b",
        "explanation": "Smishing (SMS phishing) uses text messages to trick people. Common examples: 'Your package is delayed, click here' or 'Suspicious activity on your bank account'.",
        "category": "social_engineering",
    },
    {
        "question": "Why do phishing URLs often have many dashes in the domain name?",
        "option_a": "Dashes make URLs load faster",
        "option_b": "It's a normal naming convention",
        "option_c": "Attackers combine multiple brand words to look legitimate",
        "option_d": "Dashes indicate secure websites",
        "correct_option": "c",
        "explanation": "Phishers create domains like 'apple-id-verify-login.com' using dashes to combine trusted brand names. Legitimate companies rarely use many dashes in their domains.",
        "category": "url",
    },
    {
        "question": "You receive a text: 'You won an iPhone! Click here to claim.' What type of attack is this?",
        "option_a": "Ransomware",
        "option_b": "Smishing (SMS phishing)",
        "option_c": "Brute force attack",
        "option_d": "SQL injection",
        "correct_option": "b",
        "explanation": "This is smishing — a phishing attack through SMS. Prize-winning messages that ask you to click links are almost always scams designed to steal your personal data.",
        "category": "social_engineering",
    },
    {
        "question": "What is two-factor authentication (2FA) and why is it important?",
        "option_a": "Using two different passwords for one account",
        "option_b": "A second verification step beyond just a password",
        "option_c": "Having two email addresses for backup",
        "option_d": "Logging in from two devices simultaneously",
        "correct_option": "b",
        "explanation": "2FA adds a second layer of security (like a code sent to your phone) so even if a phisher gets your password, they still can't access your account without the second factor.",
        "category": "general",
    },
    {
        "question": "Which of these email subject lines is most likely phishing?",
        "option_a": "Meeting rescheduled to 3 PM tomorrow",
        "option_b": "URGENT!!! Your account has been COMPROMISED - Act NOW!!!",
        "option_c": "Monthly newsletter - March 2024",
        "option_d": "Your order #12345 has been shipped",
        "correct_option": "b",
        "explanation": "Excessive capitalization, multiple exclamation marks, and words like 'URGENT' and 'COMPROMISED' are classic phishing indicators designed to create panic.",
        "category": "email",
    },
    {
        "question": "What is 'pharming'?",
        "option_a": "Growing organic food online",
        "option_b": "Redirecting users from legitimate websites to fake ones",
        "option_c": "Collecting social media followers",
        "option_d": "Mining cryptocurrency illegally",
        "correct_option": "b",
        "explanation": "Pharming redirects you from a legitimate website to a fake copy (by poisoning DNS records). Unlike phishing, you don't need to click a bad link — even typing the correct URL can lead to the fake site.",
        "category": "social_engineering",
    },
    {
        "question": "A website asks for your credit card to 'verify your age'. Is this legitimate?",
        "option_a": "Yes, many sites use this for age verification",
        "option_b": "Only if it's a well-known website",
        "option_c": "No, legitimate age verification never requires credit card details",
        "option_d": "Yes, if they promise not to charge you",
        "correct_option": "c",
        "explanation": "Legitimate websites never ask for credit card information to verify age. This is a common scam to steal your financial information. Real age gates use date of birth or ID verification.",
        "category": "general",
    },
    {
        "question": "What does it mean if a URL has many subdomains like login.secure.bank.verify.example.com?",
        "option_a": "It's extra secure because of multiple layers",
        "option_b": "The real domain is example.com, not bank or any other word",
        "option_c": "Each subdomain adds more encryption",
        "option_d": "It's a government-verified website",
        "correct_option": "b",
        "explanation": "In a URL, the actual domain is at the end (before the path). 'example.com' is the real domain here. Phishers add words like 'bank', 'secure', 'login' as subdomains to trick you.",
        "category": "url",
    },
    {
        "question": "Someone calls claiming to be from Microsoft saying your computer has a virus. What should you do?",
        "option_a": "Follow their instructions to fix the problem",
        "option_b": "Give them remote access to your computer",
        "option_c": "Hang up — Microsoft never makes unsolicited support calls",
        "option_d": "Ask them to email you the fix instead",
        "correct_option": "c",
        "explanation": "Microsoft (and most tech companies) never call you about viruses or computer problems. This is a tech support scam (vishing). Hang up and report the number.",
        "category": "social_engineering",
    },
    {
        "question": "Which password practice best protects against phishing?",
        "option_a": "Using the same strong password everywhere",
        "option_b": "Using unique passwords for each site + a password manager",
        "option_c": "Writing passwords on a sticky note near your computer",
        "option_d": "Changing your password to 'password123' every month",
        "correct_option": "b",
        "explanation": "If you use unique passwords for each site with a password manager, even if one password is stolen through phishing, your other accounts remain safe.",
        "category": "general",
    },
    {
        "question": "What is a 'whaling' attack?",
        "option_a": "Phishing that targets high-profile individuals like CEOs",
        "option_b": "Phishing using whale-themed emails",
        "option_c": "A large-scale phishing campaign targeting millions",
        "option_d": "Phishing through marine biology websites",
        "correct_option": "a",
        "explanation": "Whaling targets 'big fish' — executives, CEOs, and senior managers. These attacks are highly personalized and often involve fake legal documents, invoices, or urgent business requests.",
        "category": "social_engineering",
    },
    {
        "question": "You find a USB drive in a parking lot. What's the safest action?",
        "option_a": "Plug it into your computer to find the owner",
        "option_b": "Give it to building security or IT department",
        "option_c": "Plug it in but only open text files",
        "option_d": "Use it for your own storage",
        "correct_option": "b",
        "explanation": "Never plug unknown USB drives into your computer! Attackers deliberately drop infected USB drives (called 'USB baiting'). The malware can install automatically when plugged in.",
        "category": "social_engineering",
    },
]


def seed():
    """Insert quiz questions into the database."""
    app = create_app()
    with app.app_context():
        # Clear existing questions
        QuizQuestion.query.delete()

        # Add all questions
        for q_data in QUESTIONS:
            question = QuizQuestion(**q_data)
            db.session.add(question)

        db.session.commit()
        print(f"Seeded {len(QUESTIONS)} quiz questions successfully!")


if __name__ == "__main__":
    seed()
