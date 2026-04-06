"""
routes/quiz.py - Phishing Awareness Quiz Routes
=================================================
Gamification feature: users test their phishing knowledge.

Endpoints:
  GET  /api/quiz/questions - Get random quiz questions
  POST /api/quiz/submit    - Submit answers and get score
"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from extensions import db
from models import QuizQuestion, QuizAttempt

quiz_bp = Blueprint("quiz", __name__)


@quiz_bp.route("/questions", methods=["GET"])
def get_questions():
    """
    Get a random set of quiz questions.
    Query params: ?count=10 (default 10)
    Note: correct answers are NOT included in the response.
    """
    count = request.args.get("count", 10, type=int)
    count = min(count, 30)  # Cap at 30 questions max

    # Get random questions from the database
    questions = QuizQuestion.query.order_by(db.func.random()).limit(count).all()

    return jsonify({
        "questions": [q.to_dict(include_answer=False) for q in questions],
        "total": len(questions),
    })


@quiz_bp.route("/submit", methods=["POST"])
@jwt_required(optional=True)
def submit_answers():
    """
    Submit quiz answers and get results.
    Request: {"answers": [{"question_id": 1, "selected": "a"}, ...]}
    """
    data = request.get_json()
    answers = data.get("answers", [])

    if not answers:
        return jsonify({"error": "No answers provided"}), 400

    # Check each answer
    results = []
    score = 0

    for answer in answers:
        question_id = answer.get("question_id")
        selected = answer.get("selected", "").lower()

        question = QuizQuestion.query.get(question_id)
        if not question:
            continue

        is_correct = selected == question.correct_option
        if is_correct:
            score += 1

        results.append({
            "question_id": question.id,
            "selected": selected,
            "correct": question.correct_option,
            "is_correct": is_correct,
            "explanation": question.explanation,
        })

    total = len(results)

    # Save attempt if user is logged in
    user_id = get_jwt_identity()
    if user_id and total > 0:
        attempt = QuizAttempt(
            user_id=int(user_id),
            score=score,
            total=total,
        )
        db.session.add(attempt)
        db.session.commit()

    return jsonify({
        "score": score,
        "total": total,
        "percentage": round((score / total) * 100, 1) if total > 0 else 0,
        "results": results,
    })
