# PhishBuster - AI-Powered Phishing Detection

A full-stack web application that detects phishing URLs and emails using Machine Learning, with explainable AI (XAI) that tells users **why** something was flagged.

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 19 + Tailwind CSS 4 + Vite |
| Backend | Flask (Python) |
| Database | SQLite + SQLAlchemy ORM |
| ML Models | Scikit-learn (Random Forest + Logistic Regression) |
| Auth | JWT (Flask-JWT-Extended) |
| i18n | react-i18next (English, Hindi, Marathi) |

## Features

### Core
- **URL Phishing Detection** - Analyzes 9 structural features (length, HTTPS, domain patterns, etc.)
- **Email Phishing Detection** - NLP-based analysis using TF-IDF vectorization
- **Explainable AI (XAI)** - Every prediction includes a plain-English explanation of why it was flagged
- **Risk Scoring** - 0-100% risk score with visual gradient bar
- **User Authentication** - Signup/Login with JWT tokens
- **Scan History Dashboard** - Track all your past scans with pagination

### Innovative Features
- **Multilingual Support** - Full UI in English, Hindi, and Marathi
- **Phishing Awareness Quiz** - 25 interactive questions with explanations to educate users
- **Chrome Extension Concept** - Design document for a future browser extension

### UI/UX
- 3D card tilt effects on mouse hover
- Animated floating gradient orbs background
- Glassmorphism design with backdrop blur
- Fully responsive (mobile + desktop)

## Project Structure

```
PhishBuster/
├── frontend/          # React + Vite + Tailwind
│   └── src/
│       ├── pages/     # Home, UrlChecker, EmailChecker, Dashboard, Quiz, etc.
│       ├── components/# Reusable UI components (TiltCard, RiskBar, XAI panels)
│       ├── context/   # AuthContext (login state)
│       └── i18n/      # Translations (en, hi, mr)
├── backend/           # Flask API
│   ├── routes/        # auth, predict, history, stats, quiz
│   ├── services/      # ML prediction + XAI explanation services
│   ├── models.py      # SQLAlchemy models (User, ScanHistory, Quiz)
│   └── utils.py       # Feature extraction + text preprocessing
├── model/             # Trained .pkl model files
└── dataset/           # Training CSV datasets
```

## Setup & Run

### Prerequisites
- Python 3.10+
- Node.js 18+

### Backend
```bash
cd backend
pip install -r requirements.txt
python seed_quiz.py    # Populate quiz questions (run once)
python app.py          # Starts on http://localhost:5000
```

### Frontend
```bash
cd frontend
npm install
npm run dev            # Starts on http://localhost:5173
```

### Retrain Models (Optional)
```bash
cd backend
python generate_dataset.py   # Generate synthetic datasets
python train_models.py       # Train and save models
```

## ML Models

| Model | Algorithm | Features | Accuracy |
|-------|-----------|----------|----------|
| URL Detection | Random Forest (100 trees) | 9 structural URL features | ~95%+ |
| Email Detection | Logistic Regression + TF-IDF | Top 5000 words | ~97%+ |

### URL Features Extracted
1. URL length
2. HTTPS usage
3. '@' symbol presence
4. Dashes in domain
5. Number of subdomains
6. Digit count
7. Special characters (?, =, &, #, %)
8. Path length
9. IP address as hostname

## API Endpoints

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | /api/auth/signup | No | Register user |
| POST | /api/auth/login | No | Login, get JWT |
| POST | /api/predict/url | Optional | Scan a URL |
| POST | /api/predict/email | Optional | Scan email text |
| GET | /api/history | Yes | Scan history |
| GET | /api/stats | Optional | Dashboard stats |
| GET | /api/quiz/questions | No | Quiz questions |
| POST | /api/quiz/submit | Optional | Submit quiz answers |

## Resume Description

> **PhishBuster - AI-Powered Phishing Detection System**
>
> Built a full-stack phishing detection web application using React, Flask, and Scikit-learn. Implemented ML models (Random Forest for URL analysis, Logistic Regression + TF-IDF for email analysis) achieving 95%+ accuracy. Features include Explainable AI (XAI) that provides human-readable explanations for predictions, JWT-based user authentication with scan history tracking, multilingual support (English/Hindi/Marathi), and a gamified phishing awareness quiz. Designed a modern 3D glassmorphism UI with interactive card animations.
>
> **Tech:** React, Tailwind CSS, Flask, SQLAlchemy, Scikit-learn, JWT, i18next

## License

MIT
