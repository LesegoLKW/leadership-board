from collections import defaultdict

from database import get_quiz_results
from scoring import calculate_quiz_points


def calculate_quiz_leaderboard():
    results = get_quiz_results()

    # Group quiz attempts by student and quiz.
    student_quizzes = defaultdict(list)

    for result in results:
        key = (
            result["student_id"],
            result["quiz_id"]
        )

        student_quizzes[key].append(result)

    leaderboard = {}

    for (student_id, quiz_id), attempts in student_quizzes.items():

        # Ignore invalid results.
        valid_attempts = [
            attempt
            for attempt in attempts
            if attempt["total_questions"] and attempt["total_questions"] > 0
        ]

        if not valid_attempts:
            continue

        # Best attempt = highest percentage.
        best_attempt = max(
            valid_attempts,
            key=lambda attempt: (
                attempt["score"] / attempt["total_questions"]
            )
        )

        points = calculate_quiz_points(
            best_attempt["score"],
            best_attempt["total_questions"]
        )

        if student_id not in leaderboard:
            leaderboard[student_id] = {
                "student_id": student_id,
                "first_name": best_attempt["first_name"],
                "last_name": best_attempt["last_name"],
                "school_id": best_attempt["school_id"],
                "grade": best_attempt["grade"],
                "quiz_points": 0,
                "quizzes_completed": 0
            }

        leaderboard[student_id]["quiz_points"] += points
        leaderboard[student_id]["quizzes_completed"] += 1

    return sorted(
        leaderboard.values(),
        key=lambda student: student["quiz_points"],
        reverse=True
    )